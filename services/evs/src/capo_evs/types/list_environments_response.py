"""Generated from Smithy shape ``com.amazonaws.evs#ListEnvironmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_evs.types.environment_summary_list
    import capo_evs.types.pagination_token


class ListEnvironmentsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_evs.types.pagination_token.PaginationToken"]
    """<p>A unique pagination token for next page results. Make the call again using this token to retrieve the next page.</p>"""
    environment_summaries: NotRequired[
        "capo_evs.types.environment_summary_list.EnvironmentSummaryList"
    ]
    """<p>A list of environments with summarized environment details.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListEnvironmentsResponse:
    out: ListEnvironmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("environmentSummaries") is not None:
        import capo_evs.types.environment_summary_list

        out["environment_summaries"] = (
            capo_evs.types.environment_summary_list._deserialize_aws_json_1_0(
                data["environmentSummaries"]
            )
        )
    return out
