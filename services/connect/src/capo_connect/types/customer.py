"""Generated from Smithy shape ``com.amazonaws.connect#Customer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.device_info
    import capo_connect.types.participant_capabilities


class Customer(TypedDict, closed=True):
    device_info: NotRequired["capo_connect.types.device_info.DeviceInfo"]
    """<p>Information regarding Customer’s device.</p>"""
    capabilities: NotRequired[
        "capo_connect.types.participant_capabilities.ParticipantCapabilities"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Customer:
    out: Customer = {}  # type: ignore[typeddict-item]
    if data.get("DeviceInfo") is not None:
        import capo_connect.types.device_info

        out["device_info"] = capo_connect.types.device_info._deserialize_json(
            data["DeviceInfo"]
        )
    if data.get("Capabilities") is not None:
        import capo_connect.types.participant_capabilities

        out["capabilities"] = (
            capo_connect.types.participant_capabilities._deserialize_json(
                data["Capabilities"]
            )
        )
    return out
