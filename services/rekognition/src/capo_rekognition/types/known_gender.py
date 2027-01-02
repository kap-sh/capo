"""Generated from Smithy shape ``com.amazonaws.rekognition#KnownGender``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.known_gender_type


class KnownGender(TypedDict, closed=True):
    type: NotRequired["capo_rekognition.types.known_gender_type.KnownGenderType"]
    """<p>A string value of the KnownGender info about the Celebrity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> KnownGender:
    out: KnownGender = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_rekognition.types.known_gender_type

        out["type"] = (
            capo_rekognition.types.known_gender_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    return out
