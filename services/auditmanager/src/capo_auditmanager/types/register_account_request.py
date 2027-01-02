"""Generated from Smithy shape ``com.amazonaws.auditmanager#RegisterAccountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.account_id
    import capo_auditmanager.types.kms_key


class RegisterAccountRequest(TypedDict, closed=True):
    kms_key: NotRequired["capo_auditmanager.types.kms_key.KmsKey"]
    """<p> The KMS key details. </p>"""
    delegated_admin_account: NotRequired["capo_auditmanager.types.account_id.AccountId"]
    """<p> The delegated administrator account for Audit Manager. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterAccountRequest) -> dict:
    out: dict = {}
    if "kms_key" in value:
        out["kmsKey"] = value["kms_key"]
    if "delegated_admin_account" in value:
        out["delegatedAdminAccount"] = value["delegated_admin_account"]
    return out
