"""Generated from Smithy shape ``com.amazonaws.braket#GetDeviceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_braket.types.device_arn


class GetDeviceRequest(TypedDict, closed=True):
    device_arn: "capo_braket.types.device_arn.DeviceArn"
    """<p>The ARN of the device to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeviceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDeviceRequest:
    out: GetDeviceRequest = {}  # type: ignore[typeddict-item]
    if data.get("deviceArn") is not None:
        out["device_arn"] = data["deviceArn"]
    else:
        out["device_arn"] = ""
    return out
