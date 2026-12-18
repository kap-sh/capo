"""Generated from Smithy shape ``com.amazonaws.wickr#BatchResetDevicesForUserRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.app_ids
    import capo_wickr.types.client_token
    import capo_wickr.types.network_id
    import capo_wickr.types.user_id


class BatchResetDevicesForUserRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network containing the user whose devices will be reset.</p>"""
    user_id: "capo_wickr.types.user_id.UserId"
    """<p>The ID of the user whose devices will be reset.</p>"""
    app_ids: "capo_wickr.types.app_ids.AppIds"
    """<p>A list of application IDs identifying the specific devices to be reset for the user. Maximum 50 devices per batch request.</p>"""
    client_token: NotRequired["capo_wickr.types.client_token.ClientToken"]
    """<p>A unique identifier for this request to ensure idempotency.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchResetDevicesForUserRequest) -> dict:
    out: dict = {}
    import capo_wickr.types.app_ids

    out["appIds"] = capo_wickr.types.app_ids.serialize_json(value["app_ids"])
    return out


def deserialize_json(data: dict) -> BatchResetDevicesForUserRequest:
    out: BatchResetDevicesForUserRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    if data.get("userId") is not None:
        out["user_id"] = data["userId"]
    else:
        out["user_id"] = ""
    if data.get("appIds") is not None:
        import capo_wickr.types.app_ids

        out["app_ids"] = capo_wickr.types.app_ids.deserialize_json(data["appIds"])
    else:
        out["app_ids"] = []
    return out


def redact_sensitive(value: BatchResetDevicesForUserRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_token" in value:
        out["client_token"] = "*** Sensitive Data Redacted ***"
    return out
