"""Generated from Smithy shape ``com.amazonaws.s3vectors#PutVectorsInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.put_input_vector

PutVectorsInputList: TypeAlias = list[
    "capo_s3vectors.types.put_input_vector.PutInputVector"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PutVectorsInputList) -> list:
    import capo_s3vectors.types.put_input_vector

    out: list = []
    for item in value:
        out.append(capo_s3vectors.types.put_input_vector._serialize_json(item))
    return out
