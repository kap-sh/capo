"""Generated from Smithy shape ``com.amazonaws.rekognition#GetCelebrityInfoRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.rekognition_unique_id


class GetCelebrityInfoRequest(TypedDict, closed=True):
    id: "capo_rekognition.types.rekognition_unique_id.RekognitionUniqueId"
    """<p>The ID for the celebrity. You get the celebrity ID from a call to the <a>RecognizeCelebrities</a> operation, which recognizes celebrities in an image. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetCelebrityInfoRequest) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    return out
