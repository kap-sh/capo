"""Generated from Smithy shape ``com.amazonaws.s3tables#ListTableBucketsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.list_table_buckets_limit
    import capo_s3tables.types.next_token
    import capo_s3tables.types.table_bucket_type


class ListTableBucketsRequest(TypedDict, closed=True):
    prefix: NotRequired["str"]
    """<p>The prefix of the table buckets.</p>"""
    continuation_token: NotRequired["capo_s3tables.types.next_token.NextToken"]
    """<p> <code>ContinuationToken</code> indicates to Amazon S3 that the list is being continued on this bucket with a token. <code>ContinuationToken</code> is obfuscated and is not a real key. You can use this <code>ContinuationToken</code> for pagination of the list results.</p>"""
    max_buckets: NotRequired[
        "capo_s3tables.types.list_table_buckets_limit.ListTableBucketsLimit"
    ]
    """<p>The maximum number of table buckets to return in the list.</p>"""
    type: NotRequired["capo_s3tables.types.table_bucket_type.TableBucketType"]
    """<p>The type of table buckets to filter by in the list.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListTableBucketsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTableBucketsRequest:
    out: ListTableBucketsRequest = {}  # type: ignore[typeddict-item]
    if data.get("prefix") is not None:
        out["prefix"] = data["prefix"]
    if data.get("continuationToken") is not None:
        out["continuation_token"] = data["continuationToken"]
    if data.get("maxBuckets") is not None:
        out["max_buckets"] = data["maxBuckets"]
    if data.get("type") is not None:
        import capo_s3tables.types.table_bucket_type

        out["type"] = capo_s3tables.types.table_bucket_type.deserialize_json(
            data["type"]
        )
    return out
