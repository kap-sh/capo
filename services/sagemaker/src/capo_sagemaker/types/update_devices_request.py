"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateDevicesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.devices
    import capo_sagemaker.types.entity_name


class UpdateDevicesRequest(TypedDict, closed=True):
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the fleet the devices belong to.</p>"""
    devices: NotRequired["capo_sagemaker.types.devices.Devices"]
    """<p>List of devices to register with Edge Manager agent.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateDevicesRequest) -> dict:
    out: dict = {}
    if "device_fleet_name" in value:
        out["DeviceFleetName"] = value["device_fleet_name"]
    if "devices" in value:
        import capo_sagemaker.types.devices

        out["Devices"] = capo_sagemaker.types.devices._serialize_aws_json_1_1(
            value["devices"]
        )
    return out
