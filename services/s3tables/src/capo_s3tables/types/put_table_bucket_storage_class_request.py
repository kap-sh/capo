"""Generated from Smithy shape ``com.amazonaws.s3tables#PutTableBucketStorageClassRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3tables.errors import DeserializationError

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
def serialize_json(value: PutTableBucketStorageClassRequest) -> dict:
    out: dict = {}
    import capo_s3tables.types.storage_class_configuration

    out["storageClassConfiguration"] = (
        capo_s3tables.types.storage_class_configuration.serialize_json(
            value["storage_class_configuration"]
        )
    )
    return out


def deserialize_json(data: dict) -> PutTableBucketStorageClassRequest:
    out: PutTableBucketStorageClassRequest = {}  # type: ignore[typeddict-item]
    if data.get("tableBucketARN") is not None:
        out["table_bucket_arn"] = data["tableBucketARN"]
    else:
        out["table_bucket_arn"] = ""
    if data.get("storageClassConfiguration") is not None:
        import capo_s3tables.types.storage_class_configuration

        out["storage_class_configuration"] = (
            capo_s3tables.types.storage_class_configuration.deserialize_json(
                data["storageClassConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "PutTableBucketStorageClassRequest.storage_class_configuration required"
        )
    return out
