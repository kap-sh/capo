"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateStorageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__integer
    import capo_kafka.types.__string
    import capo_kafka.types.provisioned_throughput
    import capo_kafka.types.storage_mode


class UpdateStorageRequest(TypedDict, closed=True):
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) of the cluster to be updated.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The version of cluster to update from. A successful operation will then generate a new version.</p>"""
    provisioned_throughput: NotRequired[
        "capo_kafka.types.provisioned_throughput.ProvisionedThroughput"
    ]
    """<p>EBS volume provisioned throughput information.</p>"""
    storage_mode: NotRequired["capo_kafka.types.storage_mode.StorageMode"]
    """<p>Controls storage mode for supported storage tiers.</p>"""
    volume_size_gb: NotRequired["capo_kafka.types.__integer.__integer"]
    """<p>size of the EBS volume to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateStorageRequest) -> dict:
    out: dict = {}
    if "current_version" in value:
        out["currentVersion"] = value["current_version"]
    if "provisioned_throughput" in value:
        import capo_kafka.types.provisioned_throughput

        out["provisionedThroughput"] = (
            capo_kafka.types.provisioned_throughput._serialize_json(
                value["provisioned_throughput"]
            )
        )
    if "storage_mode" in value:
        import capo_kafka.types.storage_mode

        out["storageMode"] = capo_kafka.types.storage_mode._serialize_json(
            value["storage_mode"]
        )
    if "volume_size_gb" in value:
        out["volumeSizeGB"] = value["volume_size_gb"]
    return out
