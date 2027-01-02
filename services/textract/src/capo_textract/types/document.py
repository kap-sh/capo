"""Generated from Smithy shape ``com.amazonaws.textract#Document``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.image_blob
    import capo_textract.types.s3_object


class Document(TypedDict, closed=True):
    bytes: NotRequired["capo_textract.types.image_blob.ImageBlob"]
    """<p>A blob of base64-encoded document bytes. The maximum size of a document that's provided in a blob of bytes is 5 MB. The document bytes must be in PNG or JPEG format.</p> <p>If you're using an AWS SDK to call Amazon Textract, you might not need to base64-encode image bytes passed using the <code>Bytes</code> field. </p>"""
    s3_object: NotRequired["capo_textract.types.s3_object.S3Object"]
    """<p>Identifies an S3 object as the document source. The maximum size of a document that's stored in an S3 bucket is 5 MB.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Document) -> dict:
    out: dict = {}
    if "bytes" in value:
        import capo_textract.types.image_blob

        out["Bytes"] = capo_textract.types.image_blob._serialize_aws_json_1_1(
            value["bytes"]
        )
    if "s3_object" in value:
        import capo_textract.types.s3_object

        out["S3Object"] = capo_textract.types.s3_object._serialize_aws_json_1_1(
            value["s3_object"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Document) -> dict:
    out: dict = {}
    if "bytes" in value:
        import capo_textract.types.image_blob

        out["Bytes"] = capo_textract.types.image_blob._serialize_cbor(value["bytes"])
    if "s3_object" in value:
        import capo_textract.types.s3_object

        out["S3Object"] = capo_textract.types.s3_object._serialize_cbor(
            value["s3_object"]
        )
    return out
