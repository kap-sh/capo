"""Generated from Smithy shape ``com.amazonaws.devicefarm#DevicePoolCompatibilityResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.boolean
    import capo_device_farm.types.device
    import capo_device_farm.types.incompatibility_messages


class DevicePoolCompatibilityResult(TypedDict, closed=True):
    device: NotRequired["capo_device_farm.types.device.Device"]
    """<p>The device (phone or tablet) to return information about.</p>"""
    compatible: NotRequired["capo_device_farm.types.boolean.Boolean"]
    """<p>Whether the result was compatible with the device pool.</p>"""
    incompatibility_messages: NotRequired[
        "capo_device_farm.types.incompatibility_messages.IncompatibilityMessages"
    ]
    """<p>Information about the compatibility.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DevicePoolCompatibilityResult:
    out: DevicePoolCompatibilityResult = {}  # type: ignore[typeddict-item]
    if data.get("device") is not None:
        import capo_device_farm.types.device

        out["device"] = capo_device_farm.types.device._deserialize_aws_json_1_1(
            data["device"]
        )
    if data.get("compatible") is not None:
        out["compatible"] = data["compatible"]
    if data.get("incompatibilityMessages") is not None:
        import capo_device_farm.types.incompatibility_messages

        out["incompatibility_messages"] = (
            capo_device_farm.types.incompatibility_messages._deserialize_aws_json_1_1(
                data["incompatibilityMessages"]
            )
        )
    return out
