"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeviceStats``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.long


class DeviceStats(TypedDict, closed=True):
    connected_device_count: NotRequired["capo_sagemaker.types.long.Long"]
    """<p>The number of devices connected with a heartbeat.</p>"""
    registered_device_count: NotRequired["capo_sagemaker.types.long.Long"]
    """<p>The number of registered devices.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeviceStats:
    out: DeviceStats = {}  # type: ignore[typeddict-item]
    if data.get("ConnectedDeviceCount") is not None:
        out["connected_device_count"] = data["ConnectedDeviceCount"]
    if data.get("RegisteredDeviceCount") is not None:
        out["registered_device_count"] = data["RegisteredDeviceCount"]
    return out
