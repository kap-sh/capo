"""Generated from Smithy shape ``com.amazonaws.glue#DataLakeAccessPropertiesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.boolean
    import capo_glue.types.iam_role_arn
    import capo_glue.types.name_string
    import capo_glue.types.resource_arn_string


class DataLakeAccessPropertiesOutput(TypedDict, closed=True):
    data_lake_access: "capo_glue.types.boolean.Boolean"
    """<p>Turns on or off data lake access for Apache Spark applications that access Amazon Redshift databases in the Data Catalog.</p>"""
    data_transfer_role: NotRequired["capo_glue.types.iam_role_arn.IAMRoleArn"]
    """<p>A role that will be assumed by Glue for transferring data into/out of the staging bucket during a query.</p>"""
    kms_key: NotRequired["capo_glue.types.resource_arn_string.ResourceArnString"]
    """<p>An encryption key that will be used for the staging bucket that will be created along with the catalog.</p>"""
    managed_workgroup_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The managed Redshift Serverless compute name that is created for your catalog resource.</p>"""
    managed_workgroup_status: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The managed Redshift Serverless compute status.</p>"""
    redshift_database_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The default Redshift database resource name in the managed compute.</p>"""
    status_message: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>A message that gives more detailed information about the managed workgroup status.</p>"""
    catalog_type: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>Specifies a federated catalog type for the native catalog resource. The currently supported type is <code>aws:redshift</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataLakeAccessPropertiesOutput:
    out: DataLakeAccessPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("DataLakeAccess") is not None:
        out["data_lake_access"] = data["DataLakeAccess"]
    else:
        out["data_lake_access"] = False
    if data.get("DataTransferRole") is not None:
        out["data_transfer_role"] = data["DataTransferRole"]
    if data.get("KmsKey") is not None:
        out["kms_key"] = data["KmsKey"]
    if data.get("ManagedWorkgroupName") is not None:
        out["managed_workgroup_name"] = data["ManagedWorkgroupName"]
    if data.get("ManagedWorkgroupStatus") is not None:
        out["managed_workgroup_status"] = data["ManagedWorkgroupStatus"]
    if data.get("RedshiftDatabaseName") is not None:
        out["redshift_database_name"] = data["RedshiftDatabaseName"]
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("CatalogType") is not None:
        out["catalog_type"] = data["CatalogType"]
    return out
