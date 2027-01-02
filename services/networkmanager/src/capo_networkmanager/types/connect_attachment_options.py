"""Generated from Smithy shape ``com.amazonaws.networkmanager#ConnectAttachmentOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.tunnel_protocol


class ConnectAttachmentOptions(TypedDict, closed=True):
    protocol: NotRequired["capo_networkmanager.types.tunnel_protocol.TunnelProtocol"]
    """<p>The protocol used for the attachment connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectAttachmentOptions) -> dict:
    out: dict = {}
    if "protocol" in value:
        import capo_networkmanager.types.tunnel_protocol

        out["Protocol"] = capo_networkmanager.types.tunnel_protocol._serialize_json(
            value["protocol"]
        )
    return out


def _deserialize_json(data: dict) -> ConnectAttachmentOptions:
    out: ConnectAttachmentOptions = {}  # type: ignore[typeddict-item]
    if data.get("Protocol") is not None:
        import capo_networkmanager.types.tunnel_protocol

        out["protocol"] = capo_networkmanager.types.tunnel_protocol._deserialize_json(
            data["Protocol"]
        )
    return out
