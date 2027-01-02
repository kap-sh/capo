"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecyclePolicySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time_timestamp
    import capo_imagebuilder.types.lifecycle_policy_arn
    import capo_imagebuilder.types.lifecycle_policy_resource_type
    import capo_imagebuilder.types.lifecycle_policy_status
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.resource_name
    import capo_imagebuilder.types.role_name_or_arn
    import capo_imagebuilder.types.tag_map


class LifecyclePolicySummary(TypedDict, closed=True):
    arn: NotRequired["capo_imagebuilder.types.lifecycle_policy_arn.LifecyclePolicyArn"]
    """<p>The Amazon Resource Name (ARN) of the lifecycle policy.</p>"""
    name: NotRequired["capo_imagebuilder.types.resource_name.ResourceName"]
    """<p>The name of the lifecycle policy.</p>"""
    description: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Optional description for the lifecycle policy.</p>"""
    status: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_status.LifecyclePolicyStatus"
    ]
    """<p>The lifecycle policy resource status.</p>"""
    execution_role: NotRequired[
        "capo_imagebuilder.types.role_name_or_arn.RoleNameOrArn"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the IAM role that Image Builder uses to run the lifecycle policy.</p>"""
    resource_type: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_resource_type.LifecyclePolicyResourceType"
    ]
    """<p>The type of resources the lifecycle policy targets.</p>"""
    date_created: NotRequired[
        "capo_imagebuilder.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The timestamp when Image Builder created the lifecycle policy resource.</p>"""
    date_updated: NotRequired[
        "capo_imagebuilder.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The timestamp when Image Builder updated the lifecycle policy resource.</p>"""
    date_last_run: NotRequired[
        "capo_imagebuilder.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The timestamp for the last time Image Builder ran the lifecycle policy.</p>"""
    tags: NotRequired["capo_imagebuilder.types.tag_map.TagMap"]
    """<p>To help manage your lifecycle policy resources, you can assign your own metadata to each resource in the form of tags. Each tag consists of a key and an optional value, both of which you define.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifecyclePolicySummary:
    out: LifecyclePolicySummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_imagebuilder.types.lifecycle_policy_status

        out["status"] = (
            capo_imagebuilder.types.lifecycle_policy_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("executionRole") is not None:
        out["execution_role"] = data["executionRole"]
    if data.get("resourceType") is not None:
        import capo_imagebuilder.types.lifecycle_policy_resource_type

        out["resource_type"] = (
            capo_imagebuilder.types.lifecycle_policy_resource_type._deserialize_json(
                data["resourceType"]
            )
        )
    if data.get("dateCreated") is not None:
        import capo_imagebuilder.types.date_time_timestamp

        out["date_created"] = (
            capo_imagebuilder.types.date_time_timestamp._deserialize_json(
                data["dateCreated"]
            )
        )
    if data.get("dateUpdated") is not None:
        import capo_imagebuilder.types.date_time_timestamp

        out["date_updated"] = (
            capo_imagebuilder.types.date_time_timestamp._deserialize_json(
                data["dateUpdated"]
            )
        )
    if data.get("dateLastRun") is not None:
        import capo_imagebuilder.types.date_time_timestamp

        out["date_last_run"] = (
            capo_imagebuilder.types.date_time_timestamp._deserialize_json(
                data["dateLastRun"]
            )
        )
    if data.get("tags") is not None:
        import capo_imagebuilder.types.tag_map

        out["tags"] = capo_imagebuilder.types.tag_map._deserialize_json(data["tags"])
    return out
