"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetDevicePoolResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_pool


class GetDevicePoolResult(TypedDict, closed=True):
    device_pool: NotRequired["capo_device_farm.types.device_pool.DevicePool"]
    """<p>An object that contains information about the requested device pool.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDevicePoolResult:
    out: GetDevicePoolResult = {}  # type: ignore[typeddict-item]
    if data.get("devicePool") is not None:
        import capo_device_farm.types.device_pool

        out["device_pool"] = (
            capo_device_farm.types.device_pool._deserialize_aws_json_1_1(
                data["devicePool"]
            )
        )
    return out
