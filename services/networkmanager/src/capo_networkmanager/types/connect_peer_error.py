"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectPeerError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_error_code
    import capo_networkmanager.types.resource_arn
    import capo_networkmanager.types.server_side_string


class ConnectPeerError(TypedDict, closed=True):
    code: NotRequired[
        "capo_networkmanager.types.connect_peer_error_code.ConnectPeerErrorCode"
    ]
    """<p>The error code for the Connect peer request.</p>"""
    message: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The message associated with the error <code>code</code>.</p>"""
    resource_arn: NotRequired["capo_networkmanager.types.resource_arn.ResourceArn"]
    """<p>The ARN of the requested Connect peer resource.</p>"""
    request_id: NotRequired[
        "capo_networkmanager.types.server_side_string.ServerSideString"
    ]
    """<p>The ID of the Connect peer request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectPeerError:
    out: ConnectPeerError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_networkmanager.types.connect_peer_error_code

        out["code"] = (
            capo_networkmanager.types.connect_peer_error_code._deserialize_json(
                data["Code"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
