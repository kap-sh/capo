"""Generated from Smithy shape ``com.amazonaws.textract#InputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.s3_uri


class InputConfiguration(TypedDict, closed=True):
    s3_uri: "capo_textract.types.s3_uri.S3Uri"
    """<p>The Amazon S3 URI of the input document.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InputConfiguration) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out


def deserialize_aws_json_1_1(data: dict) -> InputConfiguration:
    out: InputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    else:
        out["s3_uri"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: InputConfiguration) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out


def deserialize_cbor(data: dict) -> InputConfiguration:
    out: InputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    else:
        out["s3_uri"] = ""
    return out
