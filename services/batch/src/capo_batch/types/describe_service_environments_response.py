"""Generated from Smithy shape ``com.amazonaws.batch#DescribeServiceEnvironmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.service_environment_detail_list
    import capo_batch.types.string


class DescribeServiceEnvironmentsResponse(TypedDict, closed=True):
    service_environments: NotRequired[
        "capo_batch.types.service_environment_detail_list.ServiceEnvironmentDetailList"
    ]
    """<p>The list of service environments that match the request.</p>"""
    next_token: NotRequired["capo_batch.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>DescribeServiceEnvironments</code> request. When the results of a <code>DescribeServiceEnvironments</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeServiceEnvironmentsResponse:
    out: DescribeServiceEnvironmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceEnvironments") is not None:
        import capo_batch.types.service_environment_detail_list

        out["service_environments"] = (
            capo_batch.types.service_environment_detail_list._deserialize_json(
                data["serviceEnvironments"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
