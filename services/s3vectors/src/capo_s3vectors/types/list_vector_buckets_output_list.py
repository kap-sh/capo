"""Generated from Smithy shape ``com.amazonaws.s3vectors#ListVectorBucketsOutputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.vector_bucket_summary

ListVectorBucketsOutputList: TypeAlias = list[
    "capo_s3vectors.types.vector_bucket_summary.VectorBucketSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListVectorBucketsOutputList:
    import capo_s3vectors.types.vector_bucket_summary

    out: ListVectorBucketsOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3vectors.types.vector_bucket_summary._deserialize_json(item))
    return out
