"""Generated from Smithy shape ``com.amazonaws.greengrass#BulkDeploymentMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__integer


class BulkDeploymentMetrics(TypedDict, closed=True):
    invalid_input_records: NotRequired["capo_greengrass.types.__integer.__integer"]
    """The total number of records that returned a non-retryable error. For example, this can occur if a group record from the input file uses an invalid format or specifies a nonexistent group version, or if the execution role doesn't grant permission to deploy a group or group version."""
    records_processed: NotRequired["capo_greengrass.types.__integer.__integer"]
    """The total number of group records from the input file that have been processed so far, or attempted."""
    retry_attempts: NotRequired["capo_greengrass.types.__integer.__integer"]
    """The total number of deployment attempts that returned a retryable error. For example, a retry is triggered if the attempt to deploy a group returns a throttling error. ''StartBulkDeployment'' retries a group deployment up to five times."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BulkDeploymentMetrics:
    out: BulkDeploymentMetrics = {}  # type: ignore[typeddict-item]
    if data.get("InvalidInputRecords") is not None:
        out["invalid_input_records"] = data["InvalidInputRecords"]
    if data.get("RecordsProcessed") is not None:
        out["records_processed"] = data["RecordsProcessed"]
    if data.get("RetryAttempts") is not None:
        out["retry_attempts"] = data["RetryAttempts"]
    return out
