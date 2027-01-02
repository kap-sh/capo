"""Generated from Smithy shape ``com.amazonaws.textract#DetectDocumentTextRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.document


class DetectDocumentTextRequest(TypedDict, closed=True):
    document: "capo_textract.types.document.Document"
    """<p>The input document as base64-encoded bytes or an Amazon S3 object. If you use the AWS CLI to call Amazon Textract operations, you can't pass image bytes. The document must be an image in JPEG or PNG format.</p> <p>If you're using an AWS SDK to call Amazon Textract, you might not need to base64-encode image bytes that are passed using the <code>Bytes</code> field. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DetectDocumentTextRequest) -> dict:
    out: dict = {}
    import capo_textract.types.document

    out["Document"] = capo_textract.types.document._serialize_aws_json_1_1(
        value["document"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DetectDocumentTextRequest) -> dict:
    out: dict = {}
    import capo_textract.types.document

    out["Document"] = capo_textract.types.document._serialize_cbor(value["document"])
    return out
