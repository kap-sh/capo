"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetDeviceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device


class GetDeviceResult(TypedDict, closed=True):
    device: NotRequired["capo_device_farm.types.device.Device"]
    """<p>An object that contains information about the requested device.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDeviceResult:
    out: GetDeviceResult = {}  # type: ignore[typeddict-item]
    if data.get("device") is not None:
        import capo_device_farm.types.device

        out["device"] = capo_device_farm.types.device._deserialize_aws_json_1_1(
            data["device"]
        )
    return out
