"""Generated from Smithy shape ``com.amazonaws.s3tables#GetTableMaintenanceJobStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.namespace_name
    import capo_s3tables.types.table_bucket_arn
    import capo_s3tables.types.table_name


class GetTableMaintenanceJobStatusRequest(TypedDict, closed=True):
    table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN"
    """<p>The Amazon Resource Name (ARN) of the table bucket.</p>"""
    namespace: "capo_s3tables.types.namespace_name.NamespaceName"
    """<p>The name of the namespace the table is associated with. </p>"""
    name: "capo_s3tables.types.table_name.TableName"
    """<p>The name of the table containing the maintenance job status you want to check.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTableMaintenanceJobStatusRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTableMaintenanceJobStatusRequest:
    out: GetTableMaintenanceJobStatusRequest = {}  # type: ignore[typeddict-item]
    if data.get("tableBucketARN") is not None:
        out["table_bucket_arn"] = data["tableBucketARN"]
    else:
        out["table_bucket_arn"] = ""
    if data.get("namespace") is not None:
        out["namespace"] = data["namespace"]
    else:
        out["namespace"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    return out
