"""Generated from Smithy shape ``com.amazonaws.s3vectors#ListVectorsOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.list_output_vector

ListVectorsOutputList: TypeAlias = list[
    "capo_s3vectors.types.list_output_vector.ListOutputVector"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListVectorsOutputList:
    import capo_s3vectors.types.list_output_vector

    out: ListVectorsOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3vectors.types.list_output_vector._deserialize_json(item))
    return out
