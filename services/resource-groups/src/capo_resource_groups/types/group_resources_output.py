"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.failed_resource_list
    import capo_resource_groups.types.pending_resource_list
    import capo_resource_groups.types.resource_arn_list


class GroupResourcesOutput(TypedDict, closed=True):
    succeeded: NotRequired[
        "capo_resource_groups.types.resource_arn_list.ResourceArnList"
    ]
    """<p>A list of Amazon resource names (ARNs) of the resources that this operation successfully added to the group.</p>"""
    failed: NotRequired[
        "capo_resource_groups.types.failed_resource_list.FailedResourceList"
    ]
    """<p>A list of Amazon resource names (ARNs) of any resources that this operation failed to add to the group.</p>"""
    pending: NotRequired[
        "capo_resource_groups.types.pending_resource_list.PendingResourceList"
    ]
    """<p>A list of Amazon resource names (ARNs) of any resources that this operation is still in the process adding to the group. These pending additions continue asynchronously. You can check the status of pending additions by using the <code> <a>ListGroupResources</a> </code> operation, and checking the <code>Resources</code> array in the response and the <code>Status</code> field of each object in that array. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupResourcesOutput:
    out: GroupResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Succeeded") is not None:
        import capo_resource_groups.types.resource_arn_list

        out["succeeded"] = (
            capo_resource_groups.types.resource_arn_list._deserialize_json(
                data["Succeeded"]
            )
        )
    if data.get("Failed") is not None:
        import capo_resource_groups.types.failed_resource_list

        out["failed"] = (
            capo_resource_groups.types.failed_resource_list._deserialize_json(
                data["Failed"]
            )
        )
    if data.get("Pending") is not None:
        import capo_resource_groups.types.pending_resource_list

        out["pending"] = (
            capo_resource_groups.types.pending_resource_list._deserialize_json(
                data["Pending"]
            )
        )
    return out
