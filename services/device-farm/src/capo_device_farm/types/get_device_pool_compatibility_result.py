"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetDevicePoolCompatibilityResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.device_pool_compatibility_results


class GetDevicePoolCompatibilityResult(TypedDict, closed=True):
    compatible_devices: NotRequired[
        "capo_device_farm.types.device_pool_compatibility_results.DevicePoolCompatibilityResults"
    ]
    """<p>Information about compatible devices.</p>"""
    incompatible_devices: NotRequired[
        "capo_device_farm.types.device_pool_compatibility_results.DevicePoolCompatibilityResults"
    ]
    """<p>Information about incompatible devices.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDevicePoolCompatibilityResult:
    out: GetDevicePoolCompatibilityResult = {}  # type: ignore[typeddict-item]
    if data.get("compatibleDevices") is not None:
        import capo_device_farm.types.device_pool_compatibility_results

        out["compatible_devices"] = (
            capo_device_farm.types.device_pool_compatibility_results._deserialize_aws_json_1_1(
                data["compatibleDevices"]
            )
        )
    if data.get("incompatibleDevices") is not None:
        import capo_device_farm.types.device_pool_compatibility_results

        out["incompatible_devices"] = (
            capo_device_farm.types.device_pool_compatibility_results._deserialize_aws_json_1_1(
                data["incompatibleDevices"]
            )
        )
    return out
