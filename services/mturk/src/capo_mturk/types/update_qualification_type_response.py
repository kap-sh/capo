"""Generated from Smithy shape ``com.amazonaws.mturk#UpdateQualificationTypeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mturk.types.qualification_type


class UpdateQualificationTypeResponse(TypedDict, closed=True):
    qualification_type: NotRequired[
        "capo_mturk.types.qualification_type.QualificationType"
    ]
    """<p> Contains a QualificationType data structure.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateQualificationTypeResponse:
    out: UpdateQualificationTypeResponse = {}  # type: ignore[typeddict-item]
    if data.get("QualificationType") is not None:
        import capo_mturk.types.qualification_type

        out["qualification_type"] = (
            capo_mturk.types.qualification_type._deserialize_aws_json_1_1(
                data["QualificationType"]
            )
        )
    return out
