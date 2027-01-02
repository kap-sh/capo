"""Generated from Smithy shape ``com.amazonaws.s3tables#PutTableBucketStorageClassRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.storage_class_configuration
    import capo_s3tables.types.table_bucket_arn


class PutTableBucketStorageClassRequest(TypedDict, closed=True):
    table_bucket_arn: "capo_s3tables.types.table_bucket_arn.TableBucketARN"
    """<p>The Amazon Resource Name (ARN) of the table bucket.</p>"""
    storage_class_configuration: (
        "capo_s3tables.types.storage_class_configuration.StorageClassConfiguration"
    )
    """<p>The storage class configuration to apply to the table bucket. This configuration will serve as the default for new tables created in this bucket.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutTableBucketStorageClassRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types.storage_class_configuration

    out["storageClassConfiguration"] = (
        capo_s3tables.types.storage_class_configuration._serialize_json(
            value["storage_class_configuration"]
        )
    )
    return out
