"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectAttachment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.attachment
    import capo_networkmanager.types.sse_connect_arn


class SseConnectAttachment(TypedDict, closed=True):
    attachment: NotRequired["capo_networkmanager.types.attachment.Attachment"]
    """<p>The attachment details.</p>"""
    sse_connect_arn: NotRequired[
        "capo_networkmanager.types.sse_connect_arn.SseConnectArn"
    ]
    """<p>The ARN of the SSE connect.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectAttachment) -> dict:
    out: dict = {}
    if "attachment" in value:
        import capo_networkmanager.types.attachment

        out["Attachment"] = capo_networkmanager.types.attachment.serialize_json(
            value["attachment"]
        )
    if "sse_connect_arn" in value:
        out["SseConnectArn"] = value["sse_connect_arn"]
    return out


def deserialize_json(data: dict) -> SseConnectAttachment:
    out: SseConnectAttachment = {}  # type: ignore[typeddict-item]
    if data.get("Attachment") is not None:
        import capo_networkmanager.types.attachment

        out["attachment"] = capo_networkmanager.types.attachment.deserialize_json(
            data["Attachment"]
        )
    if data.get("SseConnectArn") is not None:
        out["sse_connect_arn"] = data["SseConnectArn"]
    return out
