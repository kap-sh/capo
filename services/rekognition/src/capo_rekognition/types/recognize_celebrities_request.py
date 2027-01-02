"""Generated from Smithy shape ``com.amazonaws.rekognition#RecognizeCelebritiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.image


class RecognizeCelebritiesRequest(TypedDict, closed=True):
    image: "capo_rekognition.types.image.Image"
    """<p>The input image as base64-encoded bytes or an S3 object. If you use the AWS CLI to call Amazon Rekognition operations, passing base64-encoded image bytes is not supported. </p> <p>If you are using an AWS SDK to call Amazon Rekognition, you might not need to base64-encode image bytes passed using the <code>Bytes</code> field. For more information, see Images in the Amazon Rekognition developer guide.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecognizeCelebritiesRequest) -> dict:
    out: dict = {}
    import capo_rekognition.types.image

    out["Image"] = capo_rekognition.types.image._serialize_aws_json_1_1(value["image"])
    return out
