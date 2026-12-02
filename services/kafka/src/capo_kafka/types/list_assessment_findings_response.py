"""Generated from Smithy shape ``com.amazonaws.kafka#ListAssessmentFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_assessment_finding
    import capo_kafka.types.__string


class ListAssessmentFindingsResponse(TypedDict, closed=True):
    findings: NotRequired[
        "capo_kafka.types.__list_of_assessment_finding.__listOfAssessmentFinding"
    ]
    """<p>A list of findings from the assessment.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssessmentFindingsResponse) -> dict:
    out: dict = {}
    if "findings" in value:
        import capo_kafka.types.__list_of_assessment_finding

        out["findings"] = capo_kafka.types.__list_of_assessment_finding.serialize_json(
            value["findings"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAssessmentFindingsResponse:
    out: ListAssessmentFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("findings") is not None:
        import capo_kafka.types.__list_of_assessment_finding

        out["findings"] = (
            capo_kafka.types.__list_of_assessment_finding.deserialize_json(
                data["findings"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
