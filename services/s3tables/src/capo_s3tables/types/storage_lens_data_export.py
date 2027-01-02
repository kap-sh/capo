"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensDataExport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.s3_bucket_destination
    import capo_s3tables.types.storage_lens_configuration_item
    import capo_s3tables.types.storage_lens_table_destination


class StorageLensDataExport(TypedDict, closed=True):
    cloud_watch_metrics: NotRequired[
        "capo_s3tables.types.storage_lens_configuration_item.StorageLensConfigurationItem"
    ]
    """<p>Specifies whether S3 Storage Lens publishes metrics to Amazon CloudWatch.</p>"""
    s3_bucket_destination: NotRequired[
        "capo_s3tables.types.s3_bucket_destination.S3BucketDestination"
    ]
    """<p>The general purpose bucket that S3 Storage Lens exports metrics files to.</p>"""
    storage_lens_table_destination: NotRequired[
        "capo_s3tables.types.storage_lens_table_destination.StorageLensTableDestination"
    ]
    """<p>Specifies whether S3 Storage Lens exports metrics to read-only tables in the Amazon Web Services managed table bucket <code>aws-s3</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StorageLensDataExport) -> dict:
    out: dict = {}
    if "cloud_watch_metrics" in value:
        import capo_s3tables.types.storage_lens_configuration_item

        out["cloudWatchMetrics"] = (
            capo_s3tables.types.storage_lens_configuration_item._serialize_json(
                value["cloud_watch_metrics"]
            )
        )
    if "s3_bucket_destination" in value:
        import capo_s3tables.types.s3_bucket_destination

        out["s3BucketDestination"] = (
            capo_s3tables.types.s3_bucket_destination._serialize_json(
                value["s3_bucket_destination"]
            )
        )
    if "storage_lens_table_destination" in value:
        import capo_s3tables.types.storage_lens_table_destination

        out["storageLensTableDestination"] = (
            capo_s3tables.types.storage_lens_table_destination._serialize_json(
                value["storage_lens_table_destination"]
            )
        )
    return out


def _deserialize_json(data: dict) -> StorageLensDataExport:
    out: StorageLensDataExport = {}  # type: ignore[typeddict-item]
    if data.get("cloudWatchMetrics") is not None:
        import capo_s3tables.types.storage_lens_configuration_item

        out["cloud_watch_metrics"] = (
            capo_s3tables.types.storage_lens_configuration_item._deserialize_json(
                data["cloudWatchMetrics"]
            )
        )
    if data.get("s3BucketDestination") is not None:
        import capo_s3tables.types.s3_bucket_destination

        out["s3_bucket_destination"] = (
            capo_s3tables.types.s3_bucket_destination._deserialize_json(
                data["s3BucketDestination"]
            )
        )
    if data.get("storageLensTableDestination") is not None:
        import capo_s3tables.types.storage_lens_table_destination

        out["storage_lens_table_destination"] = (
            capo_s3tables.types.storage_lens_table_destination._deserialize_json(
                data["storageLensTableDestination"]
            )
        )
    return out
