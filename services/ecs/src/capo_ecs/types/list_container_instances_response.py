"""Generated from Smithy shape ``com.amazonaws.ecs#ListContainerInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string
    import capo_ecs.types.string_list


class ListContainerInstancesResponse(TypedDict, closed=True):
    container_instance_arns: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>The list of container instances with full ARN entries for each container instance associated with the specified cluster.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListContainerInstances</code> request. When the results of a <code>ListContainerInstances</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListContainerInstancesResponse:
    out: ListContainerInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("containerInstanceArns") is not None:
        import capo_ecs.types.string_list

        out["container_instance_arns"] = (
            capo_ecs.types.string_list._deserialize_aws_json_1_1(
                data["containerInstanceArns"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
