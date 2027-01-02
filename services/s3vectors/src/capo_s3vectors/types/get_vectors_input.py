"""Generated from Smithy shape ``com.amazonaws.s3vectors#GetVectorsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3vectors.types.get_vectors_input_list
    import capo_s3vectors.types.index_arn
    import capo_s3vectors.types.index_name
    import capo_s3vectors.types.vector_bucket_name


class GetVectorsInput(TypedDict, closed=True):
    vector_bucket_name: NotRequired[
        "capo_s3vectors.types.vector_bucket_name.VectorBucketName"
    ]
    """<p>The name of the vector bucket that contains the vector index. </p>"""
    index_name: NotRequired["capo_s3vectors.types.index_name.IndexName"]
    """<p>The name of the vector index.</p>"""
    index_arn: NotRequired["capo_s3vectors.types.index_arn.IndexArn"]
    """<p>The ARN of the vector index.</p>"""
    keys: "capo_s3vectors.types.get_vectors_input_list.GetVectorsInputList"
    """<p>The names of the vectors you want to return attributes for. </p>"""
    return_data: NotRequired["bool"]
    """<p>Indicates whether to include the vector data in the response. The default value is <code>false</code>.</p>"""
    return_metadata: NotRequired["bool"]
    """<p>Indicates whether to include metadata in the response. The default value is <code>false</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetVectorsInput) -> dict:
    out: dict = {}
    if "vector_bucket_name" in value:
        out["vectorBucketName"] = value["vector_bucket_name"]
    if "index_name" in value:
        out["indexName"] = value["index_name"]
    if "index_arn" in value:
        out["indexArn"] = value["index_arn"]
    import capo_s3vectors.types.get_vectors_input_list

    out["keys"] = capo_s3vectors.types.get_vectors_input_list._serialize_json(
        value["keys"]
    )
    if "return_data" in value:
        out["returnData"] = value["return_data"]
    if "return_metadata" in value:
        out["returnMetadata"] = value["return_metadata"]
    return out
