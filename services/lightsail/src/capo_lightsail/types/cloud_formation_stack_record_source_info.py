"""Generated from Smithy shape ``com.amazonaws.lightsail#CloudFormationStackRecordSourceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.cloud_formation_stack_record_source_type
    import capo_lightsail.types.non_empty_string


class CloudFormationStackRecordSourceInfo(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_lightsail.types.cloud_formation_stack_record_source_type.CloudFormationStackRecordSourceType"
    ]
    """<p>The Lightsail resource type (<code>ExportSnapshotRecord</code>).</p>"""
    name: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The name of the record.</p>"""
    arn: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) of the export snapshot record.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CloudFormationStackRecordSourceInfo:
    out: CloudFormationStackRecordSourceInfo = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        import capo_lightsail.types.cloud_formation_stack_record_source_type

        out["resource_type"] = (
            capo_lightsail.types.cloud_formation_stack_record_source_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
