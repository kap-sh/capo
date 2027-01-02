"""Generated from Smithy shape ``com.amazonaws.s3vectors#QueryVectorsOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.query_output_vector

QueryVectorsOutputList: TypeAlias = list[
    "capo_s3vectors.types.query_output_vector.QueryOutputVector"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QueryVectorsOutputList:
    import capo_s3vectors.types.query_output_vector

    out: QueryVectorsOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3vectors.types.query_output_vector._deserialize_json(item))
    return out
