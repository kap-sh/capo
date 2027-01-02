"""Generated from Smithy shape ``com.amazonaws.ecs#ListClustersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string
    import capo_ecs.types.string_list


class ListClustersResponse(TypedDict, closed=True):
    cluster_arns: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>The list of full Amazon Resource Name (ARN) entries for each cluster that's associated with your account.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListClusters</code> request. When the results of a <code>ListClusters</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListClustersResponse:
    out: ListClustersResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterArns") is not None:
        import capo_ecs.types.string_list

        out["cluster_arns"] = capo_ecs.types.string_list._deserialize_aws_json_1_1(
            data["clusterArns"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
