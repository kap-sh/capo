"""Generated from Smithy shape ``com.amazonaws.account#AcceptPrimaryEmailUpdateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.mpa_session_arn
    import capo_account.types.primary_email_update_status


class AcceptPrimaryEmailUpdateResponse(TypedDict, closed=True):
    status: NotRequired[
        "capo_account.types.primary_email_update_status.PrimaryEmailUpdateStatus"
    ]
    """<p>Retrieves the status of the accepted primary email update request. When the account is protected by multi-party approval, accepting the update starts an approval session and the status is <code>PENDING_APPROVAL</code>, which means the update is waiting for approval from the account's multi-party approval team. The primary email address changes only after the approval session is approved.</p>"""
    mpa_session_arn: NotRequired["capo_account.types.mpa_session_arn.MpaSessionArn"]
    """<p>The Amazon Resource Name (ARN) of the approval session started for the associated team. This member is present only when the update requires approval. When the update requires approval, the <code>Status</code> is <code>PENDING_APPROVAL</code> and the primary email address changes only after the session is approved.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AcceptPrimaryEmailUpdateResponse) -> dict:
    out: dict = {}
    if "status" in value:
        out["Status"] = value["status"]
    if "mpa_session_arn" in value:
        out["MpaSessionArn"] = value["mpa_session_arn"]
    return out


def deserialize_json(data: dict) -> AcceptPrimaryEmailUpdateResponse:
    out: AcceptPrimaryEmailUpdateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("MpaSessionArn") is not None:
        out["mpa_session_arn"] = data["MpaSessionArn"]
    return out
