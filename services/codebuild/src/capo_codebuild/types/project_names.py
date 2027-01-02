"""Generated from Smithy shape ``com.amazonaws.codebuild#ProjectNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.non_empty_string

ProjectNames: TypeAlias = list["capo_codebuild.types.non_empty_string.NonEmptyString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProjectNames) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ProjectNames:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProjectNames) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> ProjectNames:
    return [item for item in data if item is not None]
