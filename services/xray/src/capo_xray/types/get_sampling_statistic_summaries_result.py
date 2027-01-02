"""Generated from Smithy shape ``com.amazonaws.xray#GetSamplingStatisticSummariesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.sampling_statistic_summary_list
    import capo_xray.types.string


class GetSamplingStatisticSummariesResult(TypedDict, closed=True):
    sampling_statistic_summaries: NotRequired[
        "capo_xray.types.sampling_statistic_summary_list.SamplingStatisticSummaryList"
    ]
    """<p>Information about the number of requests instrumented for each sampling rule.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSamplingStatisticSummariesResult:
    out: GetSamplingStatisticSummariesResult = {}  # type: ignore[typeddict-item]
    if data.get("SamplingStatisticSummaries") is not None:
        import capo_xray.types.sampling_statistic_summary_list

        out["sampling_statistic_summaries"] = (
            capo_xray.types.sampling_statistic_summary_list._deserialize_json(
                data["SamplingStatisticSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
