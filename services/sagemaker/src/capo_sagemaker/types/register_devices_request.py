"""Generated from Smithy shape ``com.amazonaws.sagemaker#RegisterDevicesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.devices
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.tag_list


class RegisterDevicesRequest(TypedDict, closed=True):
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the fleet.</p>"""
    devices: NotRequired["capo_sagemaker.types.devices.Devices"]
    """<p>A list of devices to register with SageMaker Edge Manager.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>The tags associated with devices.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegisterDevicesRequest) -> dict:
    out: dict = {}
    if "device_fleet_name" in value:
        out["DeviceFleetName"] = value["device_fleet_name"]
    if "devices" in value:
        import capo_sagemaker.types.devices

        out["Devices"] = capo_sagemaker.types.devices._serialize_aws_json_1_1(
            value["devices"]
        )
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
