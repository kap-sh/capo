"""Generated from Smithy shape ``com.amazonaws.assurance#ListAssessmentOutcomesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_outcome_data_point_list
    import capo_assurance.types.pagination_token


class ListAssessmentOutcomesOutput(TypedDict, closed=True):
    assessment_outcomes: "capo_assurance.types.assessment_outcome_data_point_list.AssessmentOutcomeDataPointList"
    """<p>The points in the window, newest first. Buckets that have no score aren't included.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The token to pass to get the next page of results. Absent on the last page.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAssessmentOutcomesOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.assessment_outcome_data_point_list

    out["assessmentOutcomes"] = (
        capo_assurance.types.assessment_outcome_data_point_list.serialize_cbor(
            value["assessment_outcomes"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAssessmentOutcomesOutput:
    out: ListAssessmentOutcomesOutput = {}  # type: ignore[typeddict-item]
    if data.get("assessmentOutcomes") is not None:
        import capo_assurance.types.assessment_outcome_data_point_list

        out["assessment_outcomes"] = (
            capo_assurance.types.assessment_outcome_data_point_list.deserialize_cbor(
                data["assessmentOutcomes"]
            )
        )
    else:
        out["assessment_outcomes"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
