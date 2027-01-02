"""Generated from Smithy shape ``com.amazonaws.resourcegroups#UngroupResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.failed_resource_list
    import capo_resource_groups.types.pending_resource_list
    import capo_resource_groups.types.resource_arn_list


class UngroupResourcesOutput(TypedDict, closed=True):
    succeeded: NotRequired[
        "capo_resource_groups.types.resource_arn_list.ResourceArnList"
    ]
    """<p>A list of resources that were successfully removed from the group by this operation.</p>"""
    failed: NotRequired[
        "capo_resource_groups.types.failed_resource_list.FailedResourceList"
    ]
    """<p>A list of any resources that failed to be removed from the group by this operation.</p>"""
    pending: NotRequired[
        "capo_resource_groups.types.pending_resource_list.PendingResourceList"
    ]
    """<p>A list of any resources that are still in the process of being removed from the group by this operation. These pending removals continue asynchronously. You can check the status of pending removals by using the <code> <a>ListGroupResources</a> </code> operation. After the resource is successfully removed, it no longer appears in the response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UngroupResourcesOutput:
    out: UngroupResourcesOutput = {}  # type: ignore[typeddict-item]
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
