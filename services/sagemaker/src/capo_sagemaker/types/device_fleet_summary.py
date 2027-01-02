"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeviceFleetSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.device_fleet_arn
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.timestamp


class DeviceFleetSummary(TypedDict, closed=True):
    device_fleet_arn: NotRequired[
        "capo_sagemaker.types.device_fleet_arn.DeviceFleetArn"
    ]
    """<p>Amazon Resource Name (ARN) of the device fleet.</p>"""
    device_fleet_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>Name of the device fleet.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Timestamp of when the device fleet was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Timestamp of when the device fleet was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeviceFleetSummary:
    out: DeviceFleetSummary = {}  # type: ignore[typeddict-item]
    if data.get("DeviceFleetArn") is not None:
        out["device_fleet_arn"] = data["DeviceFleetArn"]
    if data.get("DeviceFleetName") is not None:
        out["device_fleet_name"] = data["DeviceFleetName"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
