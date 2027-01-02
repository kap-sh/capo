"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ResultsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.optional_long


class ResultsSummary(TypedDict, closed=True):
    updated_records: NotRequired[
        "capo_customer_profiles.types.optional_long.optionalLong"
    ]
    """<p>The number of records that were updated during the upload job. </p>"""
    created_records: NotRequired[
        "capo_customer_profiles.types.optional_long.optionalLong"
    ]
    """<p>The number of records that were newly created during the upload job. </p>"""
    failed_records: NotRequired[
        "capo_customer_profiles.types.optional_long.optionalLong"
    ]
    """<p>The number of records that failed to be processed during the upload job. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResultsSummary:
    out: ResultsSummary = {}  # type: ignore[typeddict-item]
    if data.get("UpdatedRecords") is not None:
        out["updated_records"] = data["UpdatedRecords"]
    if data.get("CreatedRecords") is not None:
        out["created_records"] = data["CreatedRecords"]
    if data.get("FailedRecords") is not None:
        out["failed_records"] = data["FailedRecords"]
    return out
