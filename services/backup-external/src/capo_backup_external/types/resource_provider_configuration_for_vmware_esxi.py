"""Generated from Smithy shape ``com.amazonaws.backupexternal#ResourceProviderConfigurationForVmwareEsxi``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.endpoint


class ResourceProviderConfigurationForVmwareEsxi(TypedDict, closed=True):
    endpoint: "capo_backup_external.types.endpoint.Endpoint"
    max_concurrent_streams_per_datastore: NotRequired["int"]
    """Maximum number of concurrent backup streams per datastore."""
    min_free_datastore_space_for_backup_percentage: NotRequired["float"]
    """Minimum percentage of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed."""
    min_free_datastore_space_for_backup_gb: NotRequired["float"]
    """Minimum GB of free datastore space required for a backup to proceed. Only one of percentage or GB may be passed."""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceProviderConfigurationForVmwareEsxi) -> dict:
    out: dict = {}
    out["Endpoint"] = value["endpoint"]
    if "max_concurrent_streams_per_datastore" in value:
        out["MaxConcurrentStreamsPerDatastore"] = value[
            "max_concurrent_streams_per_datastore"
        ]
    if "min_free_datastore_space_for_backup_percentage" in value:
        out["MinFreeDatastoreSpaceForBackupPercentage"] = (
            "NaN"
            if value["min_free_datastore_space_for_backup_percentage"]
            != value["min_free_datastore_space_for_backup_percentage"]
            else "Infinity"
            if value["min_free_datastore_space_for_backup_percentage"] == float("inf")
            else "-Infinity"
            if value["min_free_datastore_space_for_backup_percentage"] == float("-inf")
            else value["min_free_datastore_space_for_backup_percentage"]
        )
    if "min_free_datastore_space_for_backup_gb" in value:
        out["MinFreeDatastoreSpaceForBackupGB"] = (
            "NaN"
            if value["min_free_datastore_space_for_backup_gb"]
            != value["min_free_datastore_space_for_backup_gb"]
            else "Infinity"
            if value["min_free_datastore_space_for_backup_gb"] == float("inf")
            else "-Infinity"
            if value["min_free_datastore_space_for_backup_gb"] == float("-inf")
            else value["min_free_datastore_space_for_backup_gb"]
        )
    return out


def _deserialize_json(data: dict) -> ResourceProviderConfigurationForVmwareEsxi:
    out: ResourceProviderConfigurationForVmwareEsxi = {}  # type: ignore[typeddict-item]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    else:
        out["endpoint"] = ""
    if data.get("MaxConcurrentStreamsPerDatastore") is not None:
        out["max_concurrent_streams_per_datastore"] = data[
            "MaxConcurrentStreamsPerDatastore"
        ]
    if data.get("MinFreeDatastoreSpaceForBackupPercentage") is not None:
        out["min_free_datastore_space_for_backup_percentage"] = float(
            data["MinFreeDatastoreSpaceForBackupPercentage"]
        )
    if data.get("MinFreeDatastoreSpaceForBackupGB") is not None:
        out["min_free_datastore_space_for_backup_gb"] = float(
            data["MinFreeDatastoreSpaceForBackupGB"]
        )
    return out
