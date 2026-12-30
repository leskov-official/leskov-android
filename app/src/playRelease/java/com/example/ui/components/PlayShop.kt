package com.example.ui.components

import android.app.Activity
import android.webkit.CookieManager
import android.webkit.WebView
import androidx.webkit.WebViewCompat
import com.android.billingclient.api.*
import org.json.JSONObject
import java.net.URL
import java.net.URLEncoder
import javax.net.ssl.HttpsURLConnection
import java.util.concurrent.Executors

internal class PlayShop(private val activity: Activity) {
    private val origin = "https://lesv.online"
    private val worker = Executors.newSingleThreadExecutor()
    private var send: ((String)->Unit)? = null
    private var config: JSONObject? = null
    private var connecting = false
    private var closed = false
    private val products = mutableMapOf<String,ProductDetails>()
    private fun status(code:String) { send?.invoke(JSONObject().put("status",code).toString()) }
    private val lazyClient = lazy {
        BillingClient.newBuilder(activity)
            .enablePendingPurchases(PendingPurchasesParams.newBuilder().enableOneTimeProducts().build())
            .enableAutoServiceReconnection()
            .setListener { result, purchases ->
                when(result.responseCode) {
                    BillingClient.BillingResponseCode.OK -> purchases?.forEach(::verify)
                    BillingClient.BillingResponseCode.USER_CANCELED -> status("cancel")
                    else -> status("error")
                }
            }.build()
    }
    private val client get() = lazyClient.value
    private val verifying = mutableSetOf<String>()
    fun detachPage() { send=null; config=null; products.clear() }
    fun close() { closed=true; send=null; worker.shutdown(); if(lazyClient.isInitialized()) client.endConnection() }
    private fun verify(p:Purchase) {
        if(closed) return

        val c=config ?: return
        if(p.accountIdentifiers?.obfuscatedAccountId != c.optString("account")) return
        if(p.purchaseState == Purchase.PurchaseState.PENDING) { status("pending"); return }
        if(p.purchaseState != Purchase.PurchaseState.PURCHASED || p.quantity!=1 ||
            p.products.size!=1 || !c.getJSONObject("items").has(p.products.first())) { status("error"); return }
        val cookie=CookieManager.getInstance().getCookie(origin+"/play_lsv.php") ?: return status("retry")
        if(!verifying.add(p.purchaseToken)) return
        val body="csrf_token="+URLEncoder.encode(c.getString("csrf"),"UTF-8")+
            "&purchase="+URLEncoder.encode(p.purchaseToken,"UTF-8")
        worker.execute {
            val ok=runCatching {
                val h=URL(origin+"/play_lsv.php").openConnection() as HttpsURLConnection
                try {
                    h.instanceFollowRedirects=false
                    h.connectTimeout=6000; h.readTimeout=16000
                    h.requestMethod="POST"; h.doOutput=true
                    h.setRequestProperty("Cookie",cookie)
                    h.setRequestProperty("User-Agent","LESKOV-Android LESKOV-Play/1")
                    h.setRequestProperty("Content-Type","application/x-www-form-urlencoded")
                    h.outputStream.use { it.write(body.toByteArray()) }
                    h.responseCode==200 && h.inputStream.bufferedReader().use { JSONObject(it.readText()).optBoolean("ok") }
                } finally { h.disconnect() }
            }.getOrDefault(false)
            activity.runOnUiThread { verifying.remove(p.purchaseToken); if(!closed && config===c) status(if(ok)"done" else "retry") }
        }
    }
    private fun load() {
        val c=config ?: return
        val type=BillingClient.ProductType.INAPP
        client.queryPurchasesAsync(QueryPurchasesParams.newBuilder().setProductType(type).build()) { r, list ->
            if(!closed && config===c) { if(r.responseCode==0) list.forEach(::verify) else status("retry") }
        }
        val ids=c.getJSONObject("items").keys().asSequence().toList()
        val q=ids.map { QueryProductDetailsParams.Product.newBuilder().setProductType(type).setProductId(it).build() }
        client.queryProductDetailsAsync(QueryProductDetailsParams.newBuilder().setProductList(q).build()) { r, data ->
            if(closed || config!==c) return@queryProductDetailsAsync
            if(r.responseCode!=0 || data.productDetailsList.isEmpty()) status("error")
            for(d in data.productDetailsList) {
                val offer=d.oneTimePurchaseOfferDetailsList?.firstOrNull{ it.purchaseOptionId=="standard" && it.offerId==null } ?: continue
                products[d.productId]=d
                send?.invoke(JSONObject().put("sku",d.productId).put("price",offer.formattedPrice).toString())
            }
        }
    }
    fun install(view:WebView) {
        WebViewCompat.addWebMessageListener(view,"LeskovPlayShop",setOf(origin)) { _,m,_,main,reply ->
            val page=android.net.Uri.parse(view.url ?: "")
            if(!main || closed || page.path!="/profile.php" || page.getQueryParameter("section")!="wallet") return@addWebMessageListener
            runCatching {
                val j=JSONObject(m.data ?: "")
                if(j.optBoolean("resume") && config!=null) {
                    val current=config
                    client.queryPurchasesAsync(QueryPurchasesParams.newBuilder().setProductType(BillingClient.ProductType.INAPP).build()) { r, list ->
                        if(!closed && current===config && r.responseCode==0) list.forEach(::verify)
                    }
                } else if(j.has("items")) {
                    require(j.getJSONObject("items").length() in 1..20 && j.getString("account").length==64)
                    send={ s -> runCatching { reply.postMessage(s) } }
                    config=j;products.clear()
                    if(client.isReady) load() else if(!connecting) {
                        connecting=true
                        client.startConnection(object:BillingClientStateListener {
                            override fun onBillingServiceDisconnected(){connecting=false}
                            override fun onBillingSetupFinished(result:BillingResult){
                                connecting=false
                                if(!closed && result.responseCode==0) load() else status("error")
                            }
                        })
                    }
                } else {
                    val d=products.getValue(j.getString("buy"))
                    val item=BillingFlowParams.ProductDetailsParams.newBuilder().setProductDetails(d)
                    d.oneTimePurchaseOfferDetailsList?.firstOrNull{ it.purchaseOptionId=="standard" && it.offerId==null }?.offerToken?.takeIf{it.isNotBlank()}?.let{item.setOfferToken(it)}
                    val flow=BillingFlowParams.newBuilder().setProductDetailsParamsList(listOf(item.build()))
                        .setObfuscatedAccountId(config!!.getString("account")).build()
                    when(client.launchBillingFlow(activity,flow).responseCode){
                        BillingClient.BillingResponseCode.OK -> Unit
                        BillingClient.BillingResponseCode.ITEM_ALREADY_OWNED -> { status("retry"); load() }
                        else -> status("error")
                    }
                }
            }.onFailure { status("error") }
        }
    }
}
