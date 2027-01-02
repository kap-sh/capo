"""Generated from Smithy shape ``com.amazonaws.s3vectors#ListIndexesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.list_indexes_max_results
    import capo_s3vectors.types.list_indexes_next_token
    import capo_s3vectors.types.list_indexes_prefix
    import capo_s3vectors.types.vector_bucket_arn
    import capo_s3vectors.types.vector_bucket_name


class ListIndexesInput(TypedDict, closed=True):
    vector_bucket_name: NotRequired[
        "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
    ]
    """<p>The name of the vector bucket that contains the vector indexes. </p>"""
    vector_bucket_arn: NotRequired[
        "capo_s3vectors.types.vector_bucket_arn.VectorBucketArn"
    ]
    """<p>The ARN of the vector bucket that contains the vector indexes.</p>"""
    max_results: NotRequired[
        "capo_s3vectors.types.list_indexes_max_results.ListIndexesMaxResults"
    ]
    """<p>The maximum number of items to be returned in the response. </p>"""
    next_token: NotRequired[
        "capo_s3vectors.types.list_indexes_next_token.ListIndexesNextToken"
    ]
    """<p>The previous pagination token. </p>"""
    prefix: NotRequired["capo_s3vectors.types.list_indexes_prefix.ListIndexesPrefix"]
    """<p>Limits the response to vector indexes that begin with the specified prefix.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListIndexesInput) -> dict:
    out: dict = {}
    if "vector_bucket_name" in value:
        out["vectorBucketName"] = value["vector_bucket_name"]
    if "vector_bucket_arn" in value:
        out["vectorBucketArn"] = value["vector_bucket_arn"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "prefix" in value:
        out["prefix"] = value["prefix"]
    return out
