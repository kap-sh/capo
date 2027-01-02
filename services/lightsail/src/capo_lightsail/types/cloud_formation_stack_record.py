"""Generated from Smithy shape ``com.amazonaws.lightsail#CloudFormationStackRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.cloud_formation_stack_record_source_info_list
    import capo_lightsail.types.destination_info
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.non_empty_string
    import capo_lightsail.types.record_state
    import capo_lightsail.types.resource_location
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.resource_type


class CloudFormationStackRecord(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the CloudFormation stack record. It starts with <code>CloudFormationStackRecord</code> followed by a GUID.</p>"""
    arn: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) of the CloudFormation stack record.</p>"""
    created_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The date when the CloudFormation stack record was created.</p>"""
    location: NotRequired["capo_lightsail.types.resource_location.ResourceLocation"]
    """<p>A list of objects describing the Availability Zone and Amazon Web Services Region of the CloudFormation stack record.</p>"""
    resource_type: NotRequired["capo_lightsail.types.resource_type.ResourceType"]
    """<p>The Lightsail resource type (<code>CloudFormationStackRecord</code>).</p>"""
    state: NotRequired["capo_lightsail.types.record_state.RecordState"]
    """<p>The current state of the CloudFormation stack record.</p>"""
    source_info: NotRequired[
        "capo_lightsail.types.cloud_formation_stack_record_source_info_list.CloudFormationStackRecordSourceInfoList"
    ]
    """<p>A list of objects describing the source of the CloudFormation stack record.</p>"""
    destination_info: NotRequired[
        "capo_lightsail.types.destination_info.DestinationInfo"
    ]
    """<p>A list of objects describing the destination service, which is AWS CloudFormation, and the Amazon Resource Name (ARN) of the AWS CloudFormation stack.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CloudFormationStackRecord:
    out: CloudFormationStackRecord = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("createdAt") is not None:
        import capo_lightsail.types.iso_date

        out["created_at"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("location") is not None:
        import capo_lightsail.types.resource_location

        out["location"] = (
            capo_lightsail.types.resource_location._deserialize_aws_json_1_1(
                data["location"]
            )
        )
    if data.get("resourceType") is not None:
        import capo_lightsail.types.resource_type

        out["resource_type"] = (
            capo_lightsail.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("state") is not None:
        import capo_lightsail.types.record_state

        out["state"] = capo_lightsail.types.record_state._deserialize_aws_json_1_1(
            data["state"]
        )
    if data.get("sourceInfo") is not None:
        import capo_lightsail.types.cloud_formation_stack_record_source_info_list

        out["source_info"] = (
            capo_lightsail.types.cloud_formation_stack_record_source_info_list._deserialize_aws_json_1_1(
                data["sourceInfo"]
            )
        )
    if data.get("destinationInfo") is not None:
        import capo_lightsail.types.destination_info

        out["destination_info"] = (
            capo_lightsail.types.destination_info._deserialize_aws_json_1_1(
                data["destinationInfo"]
            )
        )
    return out
