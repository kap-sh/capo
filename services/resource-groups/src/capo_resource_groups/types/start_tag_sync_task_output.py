"""Generated from Smithy shape ``com.amazonaws.resourcegroups#StartTagSyncTaskOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_arn_v2
    import capo_resource_groups.types.group_name
    import capo_resource_groups.types.resource_query
    import capo_resource_groups.types.role_arn
    import capo_resource_groups.types.tag_key
    import capo_resource_groups.types.tag_sync_task_arn
    import capo_resource_groups.types.tag_value


class StartTagSyncTaskOutput(TypedDict, closed=True):
    group_arn: NotRequired["capo_resource_groups.types.group_arn_v2.GroupArnV2"]
    """<p>The Amazon resource name (ARN) of the application group for which you want to add or remove resources. </p>"""
    group_name: NotRequired["capo_resource_groups.types.group_name.GroupName"]
    """<p>The name of the application group to onboard and sync resources.</p>"""
    task_arn: NotRequired["capo_resource_groups.types.tag_sync_task_arn.TagSyncTaskArn"]
    """<p>The Amazon resource name (ARN) of the new tag-sync task. </p>"""
    tag_key: NotRequired["capo_resource_groups.types.tag_key.TagKey"]
    """<p>The tag key of the tag-sync task. </p>"""
    tag_value: NotRequired["capo_resource_groups.types.tag_value.TagValue"]
    """<p>The tag value of the tag-sync task. </p>"""
    resource_query: NotRequired[
        "capo_resource_groups.types.resource_query.ResourceQuery"
    ]
    role_arn: NotRequired["capo_resource_groups.types.role_arn.RoleArn"]
    """<p>The Amazon resource name (ARN) of the role assumed by the service to tag and untag resources on your behalf.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartTagSyncTaskOutput:
    out: StartTagSyncTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("GroupArn") is not None:
        out["group_arn"] = data["GroupArn"]
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    if data.get("TaskArn") is not None:
        out["task_arn"] = data["TaskArn"]
    if data.get("TagKey") is not None:
        out["tag_key"] = data["TagKey"]
    if data.get("TagValue") is not None:
        out["tag_value"] = data["TagValue"]
    if data.get("ResourceQuery") is not None:
        import capo_resource_groups.types.resource_query

        out["resource_query"] = (
            capo_resource_groups.types.resource_query._deserialize_json(
                data["ResourceQuery"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
