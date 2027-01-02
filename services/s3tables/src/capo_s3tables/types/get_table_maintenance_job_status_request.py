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
def _serialize_json(value: GetTableMaintenanceJobStatusRequest) -> dict:
    out: dict = {}
    return out
