"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemInstanceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.arn
    import capo_iotthingsgraph.types.deployment_target
    import capo_iotthingsgraph.types.greengrass_group_id
    import capo_iotthingsgraph.types.greengrass_group_version_id
    import capo_iotthingsgraph.types.group_name
    import capo_iotthingsgraph.types.system_instance_deployment_status
    import capo_iotthingsgraph.types.timestamp
    import capo_iotthingsgraph.types.urn


class SystemInstanceSummary(TypedDict, closed=True):
    id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The ID of the system instance.</p>"""
    arn: NotRequired["capo_iotthingsgraph.types.arn.Arn"]
    """<p>The ARN of the system instance.</p>"""
    status: NotRequired[
        "capo_iotthingsgraph.types.system_instance_deployment_status.SystemInstanceDeploymentStatus"
    ]
    """<p>The status of the system instance.</p>"""
    target: NotRequired["capo_iotthingsgraph.types.deployment_target.DeploymentTarget"]
    """<p>The target of the system instance.</p>"""
    greengrass_group_name: NotRequired["capo_iotthingsgraph.types.group_name.GroupName"]
    """<p>The ID of the Greengrass group where the system instance is deployed.</p>"""
    created_at: NotRequired["capo_iotthingsgraph.types.timestamp.Timestamp"]
    """<p>The date when the system instance was created.</p>"""
    updated_at: NotRequired["capo_iotthingsgraph.types.timestamp.Timestamp"]
    """<p> The date and time when the system instance was last updated.</p>"""
    greengrass_group_id: NotRequired[
        "capo_iotthingsgraph.types.greengrass_group_id.GreengrassGroupId"
    ]
    """<p>The ID of the Greengrass group where the system instance is deployed.</p>"""
    greengrass_group_version_id: NotRequired[
        "capo_iotthingsgraph.types.greengrass_group_version_id.GreengrassGroupVersionId"
    ]
    """<p>The version of the Greengrass group where the system instance is deployed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SystemInstanceSummary:
    out: SystemInstanceSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        import capo_iotthingsgraph.types.system_instance_deployment_status

        out["status"] = (
            capo_iotthingsgraph.types.system_instance_deployment_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("target") is not None:
        import capo_iotthingsgraph.types.deployment_target

        out["target"] = (
            capo_iotthingsgraph.types.deployment_target._deserialize_aws_json_1_1(
                data["target"]
            )
        )
    if data.get("greengrassGroupName") is not None:
        out["greengrass_group_name"] = data["greengrassGroupName"]
    if data.get("createdAt") is not None:
        import capo_iotthingsgraph.types.timestamp

        out["created_at"] = (
            capo_iotthingsgraph.types.timestamp._deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_iotthingsgraph.types.timestamp

        out["updated_at"] = (
            capo_iotthingsgraph.types.timestamp._deserialize_aws_json_1_1(
                data["updatedAt"]
            )
        )
    if data.get("greengrassGroupId") is not None:
        out["greengrass_group_id"] = data["greengrassGroupId"]
    if data.get("greengrassGroupVersionId") is not None:
        out["greengrass_group_version_id"] = data["greengrassGroupVersionId"]
    return out
