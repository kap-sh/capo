"""Generated from Smithy shape ``com.amazonaws.codebuild#BuildIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string

BuildIds: TypeAlias = list["capo_codebuild.types.non_empty_string.NonEmptyString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BuildIds) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> BuildIds:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BuildIds) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> BuildIds:
    return [item for item in data if item is not None]
