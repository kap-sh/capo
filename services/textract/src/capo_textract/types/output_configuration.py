"""Generated from Smithy shape ``com.amazonaws.textract#OutputConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.s3_uri


class OutputConfiguration(TypedDict, closed=True):
    s3_uri: "capo_textract.types.s3_uri.S3Uri"
    """<p>The Amazon S3 URI where the analysis results are written.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OutputConfiguration) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> OutputConfiguration:
    out: OutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    else:
        out["s3_uri"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OutputConfiguration) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out


def _deserialize_cbor(data: dict) -> OutputConfiguration:
    out: OutputConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("S3Uri") is not None:
        out["s3_uri"] = data["S3Uri"]
    else:
        out["s3_uri"] = ""
    return out
