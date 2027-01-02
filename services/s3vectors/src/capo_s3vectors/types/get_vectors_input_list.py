"""Generated from Smithy shape ``com.amazonaws.s3vectors#GetVectorsInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_key

GetVectorsInputList: TypeAlias = list["capo_s3vectors.types.vector_key.VectorKey"]


# --- restJson1 ser/de ---
def _serialize_json(value: GetVectorsInputList) -> list:
    return list(value)
