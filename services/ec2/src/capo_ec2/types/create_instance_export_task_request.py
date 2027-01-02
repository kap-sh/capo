"""Generated from Smithy shape ``com.amazonaws.ec2#CreateInstanceExportTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.export_environment
    import capo_ec2.types.export_to_s3_task_specification
    import capo_ec2.types.instance_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list


class CreateInstanceExportTaskRequest(TypedDict, closed=True):
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to apply to the export instance task during creation.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description for the conversion task or the resource being exported. The maximum length is 255 characters.</p>"""
    instance_id: NotRequired["capo_ec2.types.instance_id.InstanceId"]
    """<p>The ID of the instance.</p>"""
    target_environment: NotRequired[
        "capo_ec2.types.export_environment.ExportEnvironment"
    ]
    """<p>The target virtualization environment.</p>"""
    export_to_s3_task: NotRequired[
        "capo_ec2.types.export_to_s3_task_specification.ExportToS3TaskSpecification"
    ]
    """<p>The format and location for an export instance task.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateInstanceExportTaskRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "instance_id" in value:
        pairs.append((f"{key_prefix}InstanceId", str(value["instance_id"])))
    if "target_environment" in value:
        import capo_ec2.types.export_environment

        capo_ec2.types.export_environment._serialize_ec2_query(
            value["target_environment"], pairs, f"{key_prefix}TargetEnvironment"
        )
    if "export_to_s3_task" in value:
        import capo_ec2.types.export_to_s3_task_specification

        capo_ec2.types.export_to_s3_task_specification._serialize_ec2_query(
            value["export_to_s3_task"], pairs, f"{key_prefix}ExportToS3"
        )
