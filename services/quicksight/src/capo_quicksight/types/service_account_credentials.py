"""Generated from Smithy shape ``com.amazonaws.quicksight#ServiceAccountCredentials``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.admin_account_email
    import capo_quicksight.types.client_email
    import capo_quicksight.types.private_key


class ServiceAccountCredentials(TypedDict, closed=True):
    admin_account_email: "capo_quicksight.types.admin_account_email.AdminAccountEmail"
    """<p>The email address of the Google Workspace administrator account that the service account impersonates through domain-wide delegation. This field is required.</p>"""
    service_account_private_key: "capo_quicksight.types.private_key.PrivateKey"
    """<p>The private key of the Google service account used for domain-wide delegation. This field is required.</p>"""
    client_email: "capo_quicksight.types.client_email.ClientEmail"
    """<p>The client email address of the Google service account used for domain-wide delegation. This field is required.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceAccountCredentials) -> dict:
    out: dict = {}
    out["AdminAccountEmail"] = value["admin_account_email"]
    out["ServiceAccountPrivateKey"] = value["service_account_private_key"]
    out["ClientEmail"] = value["client_email"]
    return out


def _redact_sensitive(value: ServiceAccountCredentials) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service_account_private_key" in value:
        out["service_account_private_key"] = "*** Sensitive Data Redacted ***"
    return out
