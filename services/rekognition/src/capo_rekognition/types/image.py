"""Generated from Smithy shape ``com.amazonaws.rekognition#Image``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.image_blob
    import capo_rekognition.types.s3_object


class Image(TypedDict, closed=True):
    bytes: NotRequired["capo_rekognition.types.image_blob.ImageBlob"]
    """<p>Blob of image bytes up to 5 MBs. Note that the maximum image size you can pass to <code>DetectCustomLabels</code> is 4MB. </p>"""
    s3_object: NotRequired["capo_rekognition.types.s3_object.S3Object"]
    """<p>Identifies an S3 object as the image source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Image) -> dict:
    out: dict = {}
    if "bytes" in value:
        import capo_rekognition.types.image_blob

        out["Bytes"] = capo_rekognition.types.image_blob._serialize_aws_json_1_1(
            value["bytes"]
        )
    if "s3_object" in value:
        import capo_rekognition.types.s3_object

        out["S3Object"] = capo_rekognition.types.s3_object._serialize_aws_json_1_1(
            value["s3_object"]
        )
    return out
