"""Generated from Smithy shape ``com.amazonaws.mgn#RemoveSourceServerActionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.account_id
    import capo_mgn.types.action_id
    import capo_mgn.types.source_server_id


class RemoveSourceServerActionRequest(TypedDict, closed=True):
    source_server_id: "capo_mgn.types.source_server_id.SourceServerID"
    """<p>Source server ID of the post migration custom action to remove.</p>"""
    action_id: "capo_mgn.types.action_id.ActionID"
    """<p>Source server post migration custom action ID to remove.</p>"""
    account_id: NotRequired["capo_mgn.types.account_id.AccountID"]
    """<p>Source server post migration account ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoveSourceServerActionRequest) -> dict:
    out: dict = {}
    out["sourceServerID"] = value["source_server_id"]
    out["actionID"] = value["action_id"]
    if "account_id" in value:
        out["accountID"] = value["account_id"]
    return out
