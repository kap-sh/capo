"""Generated from Smithy shape ``com.amazonaws.textract#UndetectedDocumentTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_textract.types.non_empty_string

UndetectedDocumentTypeList: TypeAlias = list[
    "capo_textract.types.non_empty_string.NonEmptyString"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UndetectedDocumentTypeList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> UndetectedDocumentTypeList:
    return [item for item in data if item is not None]
