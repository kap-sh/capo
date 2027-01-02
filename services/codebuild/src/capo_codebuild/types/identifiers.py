"""Generated from Smithy shape ``com.amazonaws.codebuild#Identifiers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string

Identifiers: TypeAlias = list["capo_codebuild.types.non_empty_string.NonEmptyString"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Identifiers:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Identifiers:
    return [item for item in data if item is not None]
