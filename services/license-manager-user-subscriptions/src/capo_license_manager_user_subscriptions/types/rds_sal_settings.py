"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#RdsSalSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.credentials_provider


class RdsSalSettings(TypedDict, closed=True):
    rds_sal_credentials_provider: "capo_license_manager_user_subscriptions.types.credentials_provider.CredentialsProvider"
    """<p>The <code>CredentialsProvider</code> resource contains a reference to the credentials provider that's used for RDS license server user administration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RdsSalSettings) -> dict:
    out: dict = {}
    import capo_license_manager_user_subscriptions.types.credentials_provider

    out["RdsSalCredentialsProvider"] = (
        capo_license_manager_user_subscriptions.types.credentials_provider._serialize_json(
            value["rds_sal_credentials_provider"]
        )
    )
    return out
