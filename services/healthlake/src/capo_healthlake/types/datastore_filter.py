"""Generated from Smithy shape ``com.amazonaws.healthlake#DatastoreFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_healthlake.types.datastore_name
    import capo_healthlake.types.datastore_status
    import capo_healthlake.types.health_lake_timestamp


class DatastoreFilter(TypedDict, closed=True):
    datastore_name: NotRequired["capo_healthlake.types.datastore_name.DatastoreName"]
    """<p>Filter data store results by name.</p>"""
    datastore_status: NotRequired[
        "capo_healthlake.types.datastore_status.DatastoreStatus"
    ]
    """<p>Filter data store results by status.</p>"""
    created_before: NotRequired[
        "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    ]
    """<p>Filter to set cutoff dates for records. All data stores created before the specified date are included in the results. </p>"""
    created_after: NotRequired[
        "capo_healthlake.types.health_lake_timestamp.HealthLakeTimestamp"
    ]
    """<p>Filter to set cutoff dates for records. All data stores created after the specified date are included in the results.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DatastoreFilter) -> dict:
    out: dict = {}
    if "datastore_name" in value:
        out["DatastoreName"] = value["datastore_name"]
    if "datastore_status" in value:
        import capo_healthlake.types.datastore_status

        out["DatastoreStatus"] = (
            capo_healthlake.types.datastore_status._serialize_aws_json_1_0(
                value["datastore_status"]
            )
        )
    if "created_before" in value:
        import capo_healthlake.types.health_lake_timestamp

        out["CreatedBefore"] = (
            capo_healthlake.types.health_lake_timestamp._serialize_aws_json_1_0(
                value["created_before"]
            )
        )
    if "created_after" in value:
        import capo_healthlake.types.health_lake_timestamp

        out["CreatedAfter"] = (
            capo_healthlake.types.health_lake_timestamp._serialize_aws_json_1_0(
                value["created_after"]
            )
        )
    return out
