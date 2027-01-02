"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#SuccessfulRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.client_token
    import capo_connectcampaignsv2.types.dial_request_id


class SuccessfulRequest(TypedDict, closed=True):
    client_token: NotRequired["capo_connectcampaignsv2.types.client_token.ClientToken"]
    id: NotRequired["capo_connectcampaignsv2.types.dial_request_id.DialRequestId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SuccessfulRequest:
    out: SuccessfulRequest = {}  # type: ignore[typeddict-item]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    return out
