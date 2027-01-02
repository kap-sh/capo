"""Generated from Smithy shape ``com.amazonaws.devicefarm#CreateDevicePoolResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_pool


class CreateDevicePoolResult(TypedDict, closed=True):
    device_pool: NotRequired["capo_device_farm.types.device_pool.DevicePool"]
    """<p>The newly created device pool.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDevicePoolResult:
    out: CreateDevicePoolResult = {}  # type: ignore[typeddict-item]
    if data.get("devicePool") is not None:
        import capo_device_farm.types.device_pool

        out["device_pool"] = (
            capo_device_farm.types.device_pool._deserialize_aws_json_1_1(
                data["devicePool"]
            )
        )
    return out
