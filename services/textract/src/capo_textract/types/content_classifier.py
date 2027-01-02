"""Generated from Smithy shape ``com.amazonaws.textract#ContentClassifier``."""

from typing import Literal, TypeAlias

ContentClassifier: TypeAlias = Literal[
    "FreeOfPersonallyIdentifiableInformation",
    "FreeOfAdultContent",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContentClassifier) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContentClassifier) -> str:
    return value
