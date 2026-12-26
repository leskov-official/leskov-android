# Firebase LESKOV — initial configuration

Historical documentation · English · [Русский](FIREBASE_REQUIRED_RU.md) · [Eesti](FIREBASE_REQUIRED_ET.md)

> [!NOTE]
> The initial configuration record is preserved. The subsequent [check on 5 November 2026](FIREBASE_3_4_1_STATUS_RU.md) confirmed the server-side configuration without actual delivery. Current requirements and limitations: [FCM contract](BACKEND_FCM_CONTRACT.md) and [3.5.0 verification](ANDROID_3_5_0_RU.md).

The `leskov-b3863` project is registered, with Android package `com.aistudio.leskov.musix`.
The owner-provided `google-services.json` was verified and installed locally
in `app/google-services.json`. The file is excluded from Git. GitHub Actions uses
the `FIREBASE_ANDROID_CONFIG_BASE64` secret; static validation checks the project and package.

Server integration was added and applied in `/var/www/lesv.online`.
Files, patch, and remaining steps: [backend/README_RU.md](../backend/README_RU.md).

Until the server-side service account is connected and phone testing is performed,
end-to-end FCM delivery is not confirmed. The Firebase Console overview was not accessible
from the agent's environment with authorization; API/IAM settings were not checked.
