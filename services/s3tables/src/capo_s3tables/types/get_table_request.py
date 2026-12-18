"""Generated from Smithy shape ``com.amazonaws.s3tables#GetTableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.namespace_name
    import capo_s3tables.types.table_arn
    import capo_s3tables.types.table_bucket_arn
    import capo_s3tables.types.table_name


class GetTableRequest(TypedDict, closed=True):
    table_bucket_arn: NotRequired["capo_s3tables.types.table_bucket_arn.TableBucketARN"]
    """<p>The Amazon Resource Name (ARN) of the table bucket associated with the table.</p>"""
    namespace: NotRequired["capo_s3tables.types.namespace_name.NamespaceName"]
    """<p>The name of the namespace the table is associated with.</p>"""
    name: NotRequired["capo_s3tables.types.table_name.TableName"]
    """<p>The name of the table.</p>"""
    table_arn: NotRequired["capo_s3tables.types.table_arn.TableARN"]
    """<p>The Amazon Resource Name (ARN) of the table.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTableRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTableRequest:
    out: GetTableRequest = {}  # type: ignore[typeddict-item]
    if data.get("tableBucketARN") is not None:
        out["table_bucket_arn"] = data["tableBucketARN"]
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("tableArn") is not None:
        out["table_arn"] = data["tableArn"]
    return out
