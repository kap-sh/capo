"""Generated from Smithy shape ``com.amazonaws.textract#InputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.s3_uri


class InputConfiguration(TypedDict, closed=True):
    s3_uri: "capo_textract.types.s3_uri.S3Uri"
    """<p>The Amazon S3 URI of the input document.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputConfiguration) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InputConfiguration) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out
