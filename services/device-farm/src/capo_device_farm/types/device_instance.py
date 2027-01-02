"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeviceInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_name
    import capo_device_farm.types.instance_labels
    import capo_device_farm.types.instance_profile
    import capo_device_farm.types.instance_status
    import capo_device_farm.types.string


class DeviceInstance(TypedDict, closed=True):
    arn: NotRequired["capo_device_farm.types.amazon_resource_name.AmazonResourceName"]
    """<p>The Amazon Resource Name (ARN) of the device instance.</p>"""
    device_arn: NotRequired[
        "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The ARN of the device.</p>"""
    labels: NotRequired["capo_device_farm.types.instance_labels.InstanceLabels"]
    """<p>An array of strings that describe the device instance.</p>"""
    status: NotRequired["capo_device_farm.types.instance_status.InstanceStatus"]
    """<p>The status of the device instance. Valid values are listed here.</p>"""
    udid: NotRequired["capo_device_farm.types.string.String"]
    """<p>Unique device identifier for the device instance.</p>"""
    instance_profile: NotRequired[
        "capo_device_farm.types.instance_profile.InstanceProfile"
    ]
    """<p>A object that contains information about the instance profile.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeviceInstance:
    out: DeviceInstance = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("deviceArn") is not None:
        out["device_arn"] = data["deviceArn"]
    if data.get("labels") is not None:
        import capo_device_farm.types.instance_labels

        out["labels"] = (
            capo_device_farm.types.instance_labels._deserialize_aws_json_1_1(
                data["labels"]
            )
        )
    if data.get("status") is not None:
        import capo_device_farm.types.instance_status

        out["status"] = (
            capo_device_farm.types.instance_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("udid") is not None:
        out["udid"] = data["udid"]
    if data.get("instanceProfile") is not None:
        import capo_device_farm.types.instance_profile

        out["instance_profile"] = (
            capo_device_farm.types.instance_profile._deserialize_aws_json_1_1(
                data["instanceProfile"]
            )
        )
    return out
