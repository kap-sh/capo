"""Generated from Smithy shape ``com.amazonaws.comprehend#DatasetEntityRecognizerEntityList``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.s3_uri


class DatasetEntityRecognizerEntityList(TypedDict, closed=True):
    s3_uri: "capo_comprehend.types.s3_uri.S3Uri"
    """<p>Specifies the Amazon S3 location where the entity list is located.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatasetEntityRecognizerEntityList) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DatasetEntityRecognizerEntityList) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    return out
