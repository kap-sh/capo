"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.storage_lens_arn
    import capo_s3tables.types.storage_lens_aws_org
    import capo_s3tables.types.storage_lens_configuration_id
    import capo_s3tables.types.storage_lens_data_export
    import capo_s3tables.types.storage_lens_metrics_category_list
    import capo_s3tables.types.storage_lens_scope


class StorageLensConfiguration(TypedDict, closed=True):
    id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId"
    """<p>The ID of the S3 Storage Lens configuration. In a <code>PutStorageLensConfiguration</code> request, it must match <code>storageLensId</code>.</p>"""
    advanced_metrics_categories: "capo_s3tables.types.storage_lens_metrics_category_list.StorageLensMetricsCategoryList"
    """<p>The metrics categories that S3 Storage Lens collects advanced metrics for. Every configuration includes the basic storage metrics. Advanced metrics are optional and incur charges. To collect only the basic storage metrics, specify an empty list. Each category can appear in the list only once. Valid values:</p> <ul> <li> <p> <code>StorageMetrics</code> - How much data your tables store, such as meterable bytes and file counts by Apache Iceberg file type (data files, delete files, metadata files, and manifest files), and each table's maintenance settings. Specify this category to collect the advanced storage metrics in addition to the basic storage metrics.</p> </li> <li> <p> <code>ActivityMetrics</code> - How your tables are accessed, such as request counts by request type, bytes uploaded and downloaded, error counts by status code, and request latency.</p> </li> <li> <p> <code>MaintenanceMetrics</code> - What managed table maintenance did, such as the outcomes of compaction, unreferenced file removal, and snapshot expiration, including the files that each operation removed and any errors that occurred.</p> </li> </ul>"""
    include: NotRequired["capo_s3tables.types.storage_lens_scope.StorageLensScope"]
    """<p>The table buckets and Regions to include in the configuration. You can specify <code>include</code> or <code>exclude</code>, but not both. If you specify <code>include</code>, it must contain at least one table bucket or Region.</p>"""
    exclude: NotRequired["capo_s3tables.types.storage_lens_scope.StorageLensScope"]
    """<p>The table buckets and Regions to exclude from the configuration. You can specify <code>include</code> or <code>exclude</code>, but not both. If you specify <code>exclude</code>, it must contain at least one table bucket or Region.</p>"""
    data_export: NotRequired[
        "capo_s3tables.types.storage_lens_data_export.StorageLensDataExport"
    ]
    """<p>The properties of your S3 Storage Lens metrics export, including the destinations, schema, and format. If you specify <code>dataExport</code>, you must specify at least one destination.</p>"""
    is_enabled: "bool"
    """<p>Specifies whether the S3 Storage Lens configuration is enabled.</p>"""
    aws_org: NotRequired["capo_s3tables.types.storage_lens_aws_org.StorageLensAwsOrg"]
    """<p>The Amazon Web Services organization for an organization-level configuration. To create an organization-level configuration, you must send the request from the organization's management account or from a delegated administrator account for S3 Storage Lens, and trusted access for S3 Storage Lens must be enabled in Amazon Web Services Organizations. An organization-level configuration can't include or exclude specific table buckets.</p>"""
    storage_lens_arn: NotRequired["capo_s3tables.types.storage_lens_arn.StorageLensARN"]
    """<p>The Amazon Resource Name (ARN) of the S3 Storage Lens configuration, such as <code>arn:aws:s3tables:us-east-1:111122223333:storage-lens/example-configuration</code>. This property is read-only. S3 Storage Lens ignores it in a <code>PutStorageLensConfiguration</code> request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensConfiguration) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_s3tables.types.storage_lens_metrics_category_list

    out["advancedMetricsCategories"] = (
        capo_s3tables.types.storage_lens_metrics_category_list._serialize_json(
            value["advanced_metrics_categories"]
        )
    )
    if "include" in value:
        import capo_s3tables.types.storage_lens_scope

        out["include"] = capo_s3tables.types.storage_lens_scope._serialize_json(
            value["include"]
        )
    if "exclude" in value:
        import capo_s3tables.types.storage_lens_scope

        out["exclude"] = capo_s3tables.types.storage_lens_scope._serialize_json(
            value["exclude"]
        )
    if "data_export" in value:
        import capo_s3tables.types.storage_lens_data_export

        out["dataExport"] = (
            capo_s3tables.types.storage_lens_data_export._serialize_json(
                value["data_export"]
            )
        )
    out["isEnabled"] = value["is_enabled"]
    if "aws_org" in value:
        import capo_s3tables.types.storage_lens_aws_org

        out["awsOrg"] = capo_s3tables.types.storage_lens_aws_org._serialize_json(
            value["aws_org"]
        )
    if "storage_lens_arn" in value:
        out["storageLensArn"] = value["storage_lens_arn"]
    return out


def _deserialize_json(data: dict) -> StorageLensConfiguration:
    out: StorageLensConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("advancedMetricsCategories") is not None:
        import capo_s3tables.types.storage_lens_metrics_category_list

        out["advanced_metrics_categories"] = (
            capo_s3tables.types.storage_lens_metrics_category_list._deserialize_json(
                data["advancedMetricsCategories"]
            )
        )
    else:
        out["advanced_metrics_categories"] = []
    if data.get("include") is not None:
        import capo_s3tables.types.storage_lens_scope

        out["include"] = capo_s3tables.types.storage_lens_scope._deserialize_json(
            data["include"]
        )
    if data.get("exclude") is not None:
        import capo_s3tables.types.storage_lens_scope

        out["exclude"] = capo_s3tables.types.storage_lens_scope._deserialize_json(
            data["exclude"]
        )
    if data.get("dataExport") is not None:
        import capo_s3tables.types.storage_lens_data_export

        out["data_export"] = (
            capo_s3tables.types.storage_lens_data_export._deserialize_json(
                data["dataExport"]
            )
        )
    if data.get("isEnabled") is not None:
        out["is_enabled"] = data["isEnabled"]
    else:
        out["is_enabled"] = False
    if data.get("awsOrg") is not None:
        import capo_s3tables.types.storage_lens_aws_org

        out["aws_org"] = capo_s3tables.types.storage_lens_aws_org._deserialize_json(
            data["awsOrg"]
        )
    if data.get("storageLensArn") is not None:
        out["storage_lens_arn"] = data["storageLensArn"]
    return out
