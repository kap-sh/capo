"""Generated from Smithy shape ``com.amazonaws.fsx#FileCacheIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.file_cache_id

FileCacheIds: TypeAlias = list["capo_fsx.types.file_cache_id.FileCacheId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FileCacheIds) -> list:
    return list(value)
