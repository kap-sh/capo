"""Generated from Smithy shape ``com.amazonaws.wickr#BatchToggleUserSuspendStatusRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.client_token
    import capo_wickr.types.network_id
    import capo_wickr.types.user_ids


class BatchToggleUserSuspendStatusRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network where users will be suspended or unsuspended.</p>"""
    suspend: "bool"
    """<p>A boolean value indicating whether to suspend (true) or unsuspend (false) the specified users.</p>"""
    user_ids: "capo_wickr.types.user_ids.UserIds"
    """<p>A list of user IDs identifying the users whose suspend status will be toggled. Maximum 50 users per batch request.</p>"""
    client_token: NotRequired["capo_wickr.types.client_token.ClientToken"]
    """<p>A unique identifier for this request to ensure idempotency.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchToggleUserSuspendStatusRequest) -> dict:
    out: dict = {}
    import capo_wickr.types.user_ids

    out["userIds"] = capo_wickr.types.user_ids._serialize_json(value["user_ids"])
    return out


def _redact_sensitive(value: BatchToggleUserSuspendStatusRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_token" in value:
        out["client_token"] = "*** Sensitive Data Redacted ***"
    return out
