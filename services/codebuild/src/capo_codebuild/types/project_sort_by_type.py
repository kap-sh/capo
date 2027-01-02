"""Generated from Smithy shape ``com.amazonaws.codebuild#ProjectSortByType``."""

from typing import Literal, TypeAlias

ProjectSortByType: TypeAlias = Literal[
    "NAME",
    "CREATED_TIME",
    "LAST_MODIFIED_TIME",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProjectSortByType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProjectSortByType) -> str:
    return value
