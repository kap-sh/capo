"""Generated from Smithy shape ``com.amazonaws.comprehend#DatasetEntityRecognizerDocuments``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.input_format
    import capo_comprehend.types.s3_uri


class DatasetEntityRecognizerDocuments(TypedDict, closed=True):
    s3_uri: "capo_comprehend.types.s3_uri.S3Uri"
    """<p> Specifies the Amazon S3 location where the documents for the dataset are located. </p>"""
    input_format: NotRequired["capo_comprehend.types.input_format.InputFormat"]
    """<p> Specifies how the text in an input file should be processed. This is optional, and the default is ONE_DOC_PER_LINE. ONE_DOC_PER_FILE - Each file is considered a separate document. Use this option when you are processing large documents, such as newspaper articles or scientific papers. ONE_DOC_PER_LINE - Each line in a file is considered a separate document. Use this option when you are processing many short documents, such as text messages.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DatasetEntityRecognizerDocuments) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    if "input_format" in value:
        import capo_comprehend.types.input_format

        out["InputFormat"] = capo_comprehend.types.input_format._serialize_aws_json_1_1(
            value["input_format"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DatasetEntityRecognizerDocuments) -> dict:
    out: dict = {}
    out["S3Uri"] = value["s3_uri"]
    if "input_format" in value:
        import capo_comprehend.types.input_format

        out["InputFormat"] = capo_comprehend.types.input_format._serialize_cbor(
            value["input_format"]
        )
    return out
