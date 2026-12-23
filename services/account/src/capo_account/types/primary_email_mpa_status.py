"""Generated from Smithy shape ``com.amazonaws.account#PrimaryEmailMpaStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.mpa_session_arn
    import capo_account.types.primary_email_mpa_session_status


class PrimaryEmailMpaStatus(TypedDict, closed=True):
    session_arn: NotRequired["capo_account.types.mpa_session_arn.MpaSessionArn"]
    """<p>The Amazon Resource Name (ARN) of the approval session.</p>"""
    status: NotRequired[
        "capo_account.types.primary_email_mpa_session_status.PrimaryEmailMpaSessionStatus"
    ]
    """<p>The status of the approval session. Valid values:</p> <ul> <li> <p> <code>PENDING_APPROVAL</code>: The approval session is waiting for a decision from the account's multi-party approval team.</p> </li> <li> <p> <code>APPROVED</code>: The approval session ended with the team's approval.</p> </li> <li> <p> <code>CANCELLED</code>: The approval session was canceled.</p> </li> <li> <p> <code>FAILED</code>: The approval session failed.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrimaryEmailMpaStatus) -> dict:
    out: dict = {}
    if "session_arn" in value:
        out["SessionArn"] = value["session_arn"]
    if "status" in value:
        out["Status"] = value["status"]
    return out


def deserialize_json(data: dict) -> PrimaryEmailMpaStatus:
    out: PrimaryEmailMpaStatus = {}  # type: ignore[typeddict-item]
    if data.get("SessionArn") is not None:
        out["session_arn"] = data["SessionArn"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
