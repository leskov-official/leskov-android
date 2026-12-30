import sys,zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    dex=b''.join(z.read(f) for f in z.namelist() if f.endswith('.dex'))
    for tag in [b'LESKOV-Play/1',b'server_unconfigured',b'com.android.vending.billing.InAppBillingService.BIND',b'LeskovPlayShop']:
        if tag not in dex:sys.exit('Wrong Play variant or missing feature')
    if b'google_app_id' not in z.read('base/resources.pb'):sys.exit('Missing Firebase resources')
print('Play bundle markers present')
