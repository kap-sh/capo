"""Generated from Smithy shape ``com.amazonaws.wickr#BatchReinviteUserRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.client_token
    import capo_wickr.types.network_id
    import capo_wickr.types.user_ids


class BatchReinviteUserRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network where users will be reinvited.</p>"""
    user_ids: "capo_wickr.types.user_ids.UserIds"
    """<p>A list of user IDs identifying the users to be reinvited to the network. Maximum 50 users per batch request.</p>"""
    client_token: NotRequired["capo_wickr.types.client_token.ClientToken"]
    """<p>A unique identifier for this request to ensure idempotency.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchReinviteUserRequest) -> dict:
    out: dict = {}
    import capo_wickr.types.user_ids

    out["userIds"] = capo_wickr.types.user_ids._serialize_json(value["user_ids"])
    return out


def _redact_sensitive(value: BatchReinviteUserRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_token" in value:
        out["client_token"] = "*** Sensitive Data Redacted ***"
    return out
