"""Generated from Smithy shape ``com.amazonaws.s3vectors#GetVectorsOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.get_output_vector

GetVectorsOutputList: TypeAlias = list[
    "capo_s3vectors.types.get_output_vector.GetOutputVector"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GetVectorsOutputList:
    import capo_s3vectors.types.get_output_vector

    out: GetVectorsOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3vectors.types.get_output_vector._deserialize_json(item))
    return out
