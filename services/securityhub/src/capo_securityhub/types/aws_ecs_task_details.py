"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ecs_container_details_list
    import capo_securityhub.types.aws_ecs_task_volume_details_list
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDetails(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) of the cluster that hosts the task. </p>"""
    task_definition_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the task definition that creates the task. </p>"""
    version: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The version counter for the task. </p>"""
    created_at: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Unix timestamp for the time when the task was created. More specifically, it's for the time when the task entered the <code>PENDING</code> state. </p>"""
    started_at: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Unix timestamp for the time when the task started. More specifically, it's for the time when the task transitioned from the <code>PENDING</code> state to the <code>RUNNING</code> state. </p>"""
    started_by: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The tag specified when a task is started. If an Amazon ECS service started the task, the <code>startedBy</code> parameter contains the deployment ID of that service. </p>"""
    group: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the task group that's associated with the task. </p>"""
    volumes: NotRequired[
        "capo_securityhub.types.aws_ecs_task_volume_details_list.AwsEcsTaskVolumeDetailsList"
    ]
    """<p>Details about the data volume that is used in a task definition. </p>"""
    containers: NotRequired[
        "capo_securityhub.types.aws_ecs_container_details_list.AwsEcsContainerDetailsList"
    ]
    """<p>The containers that are associated with the task. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsTaskDetails) -> dict:
    out: dict = {}
    if "cluster_arn" in value:
        out["ClusterArn"] = value["cluster_arn"]
    if "task_definition_arn" in value:
        out["TaskDefinitionArn"] = value["task_definition_arn"]
    if "version" in value:
        out["Version"] = value["version"]
    if "created_at" in value:
        out["CreatedAt"] = value["created_at"]
    if "started_at" in value:
        out["StartedAt"] = value["started_at"]
    if "started_by" in value:
        out["StartedBy"] = value["started_by"]
    if "group" in value:
        out["Group"] = value["group"]
    if "volumes" in value:
        import capo_securityhub.types.aws_ecs_task_volume_details_list

        out["Volumes"] = (
            capo_securityhub.types.aws_ecs_task_volume_details_list._serialize_json(
                value["volumes"]
            )
        )
    if "containers" in value:
        import capo_securityhub.types.aws_ecs_container_details_list

        out["Containers"] = (
            capo_securityhub.types.aws_ecs_container_details_list._serialize_json(
                value["containers"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsEcsTaskDetails:
    out: AwsEcsTaskDetails = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    if data.get("TaskDefinitionArn") is not None:
        out["task_definition_arn"] = data["TaskDefinitionArn"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("CreatedAt") is not None:
        out["created_at"] = data["CreatedAt"]
    if data.get("StartedAt") is not None:
        out["started_at"] = data["StartedAt"]
    if data.get("StartedBy") is not None:
        out["started_by"] = data["StartedBy"]
    if data.get("Group") is not None:
        out["group"] = data["Group"]
    if data.get("Volumes") is not None:
        import capo_securityhub.types.aws_ecs_task_volume_details_list

        out["volumes"] = (
            capo_securityhub.types.aws_ecs_task_volume_details_list._deserialize_json(
                data["Volumes"]
            )
        )
    if data.get("Containers") is not None:
        import capo_securityhub.types.aws_ecs_container_details_list

        out["containers"] = (
            capo_securityhub.types.aws_ecs_container_details_list._deserialize_json(
                data["Containers"]
            )
        )
    return out
