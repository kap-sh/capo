"""Generated from Smithy shape ``com.amazonaws.mturk#GetQualificationScoreResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.qualification


class GetQualificationScoreResponse(TypedDict, closed=True):
    qualification: NotRequired["capo_mturk.types.qualification.Qualification"]
    """<p> The Qualification data structure of the Qualification assigned to a user, including the Qualification type and the value (score). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetQualificationScoreResponse:
    out: GetQualificationScoreResponse = {}  # type: ignore[typeddict-item]
    if data.get("Qualification") is not None:
        import capo_mturk.types.qualification

        out["qualification"] = capo_mturk.types.qualification._deserialize_aws_json_1_1(
            data["Qualification"]
        )
    return out
