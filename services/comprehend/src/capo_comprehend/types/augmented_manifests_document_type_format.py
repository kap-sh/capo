"""Generated from Smithy shape ``com.amazonaws.comprehend#AugmentedManifestsDocumentTypeFormat``."""

from typing import Literal, TypeAlias, cast

AugmentedManifestsDocumentTypeFormat: TypeAlias = Literal[
    "PLAIN_TEXT_DOCUMENT",
    "SEMI_STRUCTURED_DOCUMENT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AugmentedManifestsDocumentTypeFormat) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> AugmentedManifestsDocumentTypeFormat:
    return cast(AugmentedManifestsDocumentTypeFormat, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AugmentedManifestsDocumentTypeFormat) -> str:
    return value


def _deserialize_cbor(data: str) -> AugmentedManifestsDocumentTypeFormat:
    return cast(AugmentedManifestsDocumentTypeFormat, data)
