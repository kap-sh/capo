"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.region_list
    import capo_s3tables.types.table_bucket_arn_list


class StorageLensScope(TypedDict, closed=True):
    table_buckets: NotRequired[
        "capo_s3tables.types.table_bucket_arn_list.TableBucketARNList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the table buckets, up to 50.</p>"""
    regions: NotRequired["capo_s3tables.types.region_list.RegionList"]
    """<p>The Regions, such as <code>us-east-1</code>, up to 50. A configuration can report on table buckets in Regions other than its home Region.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensScope) -> dict:
    out: dict = {}
    if "table_buckets" in value:
        import capo_s3tables.types.table_bucket_arn_list

        out["tableBuckets"] = capo_s3tables.types.table_bucket_arn_list._serialize_json(
            value["table_buckets"]
        )
    if "regions" in value:
        import capo_s3tables.types.region_list

        out["regions"] = capo_s3tables.types.region_list._serialize_json(
            value["regions"]
        )
    return out


def _deserialize_json(data: dict) -> StorageLensScope:
    out: StorageLensScope = {}  # type: ignore[typeddict-item]
    if data.get("tableBuckets") is not None:
        import capo_s3tables.types.table_bucket_arn_list

        out["table_buckets"] = (
            capo_s3tables.types.table_bucket_arn_list._deserialize_json(
                data["tableBuckets"]
            )
        )
    if data.get("regions") is not None:
        import capo_s3tables.types.region_list

        out["regions"] = capo_s3tables.types.region_list._deserialize_json(
            data["regions"]
        )
    return out
