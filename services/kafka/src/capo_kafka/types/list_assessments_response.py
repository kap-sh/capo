"""Generated from Smithy shape ``com.amazonaws.kafka#ListAssessmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__list_of_assessment_info
    import capo_kafka.types.__string


class ListAssessmentsResponse(TypedDict, closed=True):
    assessments: NotRequired[
        "capo_kafka.types.__list_of_assessment_info.__listOfAssessmentInfo"
    ]
    """<p>A list of assessment summaries.</p>"""
    next_token: NotRequired["capo_kafka.types.__string.__string"]
    """<p>If the response is truncated, it returns a nextToken. Send this in the subsequent request to get the remaining results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAssessmentsResponse) -> dict:
    out: dict = {}
    if "assessments" in value:
        import capo_kafka.types.__list_of_assessment_info

        out["assessments"] = capo_kafka.types.__list_of_assessment_info.serialize_json(
            value["assessments"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAssessmentsResponse:
    out: ListAssessmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("assessments") is not None:
        import capo_kafka.types.__list_of_assessment_info

        out["assessments"] = (
            capo_kafka.types.__list_of_assessment_info.deserialize_json(
                data["assessments"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
