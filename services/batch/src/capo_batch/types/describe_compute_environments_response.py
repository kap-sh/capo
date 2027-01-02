"""Generated from Smithy shape ``com.amazonaws.batch#DescribeComputeEnvironmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.compute_environment_detail_list
    import capo_batch.types.string


class DescribeComputeEnvironmentsResponse(TypedDict, closed=True):
    compute_environments: NotRequired[
        "capo_batch.types.compute_environment_detail_list.ComputeEnvironmentDetailList"
    ]
    """<p>The list of compute environments.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeComputeEnvironments</code> request. When the results of a <code>DescribeComputeEnvironments</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeComputeEnvironmentsResponse:
    out: DescribeComputeEnvironmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("computeEnvironments") is not None:
        import capo_batch.types.compute_environment_detail_list

        out["compute_environments"] = (
            capo_batch.types.compute_environment_detail_list._deserialize_json(
                data["computeEnvironments"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
