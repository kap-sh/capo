"""Generated from Smithy shape ``com.amazonaws.glue#BatchDeleteTableVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.version_string

BatchDeleteTableVersionList: TypeAlias = list[
    "capo_glue.types.version_string.VersionString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDeleteTableVersionList) -> list:
    return list(value)
