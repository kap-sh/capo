"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#WebNotificationContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.browser_id
    import capo_connectcampaignsv2.types.session_id


class WebNotificationContext(TypedDict, closed=True):
    session_id: NotRequired["capo_connectcampaignsv2.types.session_id.SessionId"]
    browser_id: NotRequired["capo_connectcampaignsv2.types.browser_id.BrowserId"]


# --- restJson1 ser/de ---
def _serialize_json(value: WebNotificationContext) -> dict:
    out: dict = {}
    if "session_id" in value:
        out["sessionId"] = value["session_id"]
    if "browser_id" in value:
        out["browserId"] = value["browser_id"]
    return out
