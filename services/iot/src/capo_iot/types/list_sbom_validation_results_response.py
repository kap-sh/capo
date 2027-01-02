"""Generated from Smithy shape ``com.amazonaws.iot#ListSbomValidationResultsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.sbom_validation_result_summary_list


class ListSbomValidationResultsResponse(TypedDict, closed=True):
    validation_result_summaries: NotRequired[
        "capo_iot.types.sbom_validation_result_summary_list.SbomValidationResultSummaryList"
    ]
    """<p>A summary of the validation results for each software bill of materials attached to a software package version.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token that can be used to retrieve the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSbomValidationResultsResponse:
    out: ListSbomValidationResultsResponse = {}  # type: ignore[typeddict-item]
    if data.get("validationResultSummaries") is not None:
        import capo_iot.types.sbom_validation_result_summary_list

        out["validation_result_summaries"] = (
            capo_iot.types.sbom_validation_result_summary_list._deserialize_json(
                data["validationResultSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
