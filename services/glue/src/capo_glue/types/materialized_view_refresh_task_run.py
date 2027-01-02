"""Generated from Smithy shape ``com.amazonaws.glue#MaterializedViewRefreshTaskRun``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.account_id
    import capo_glue.types.byte_count
    import capo_glue.types.catalog_id_string
    import capo_glue.types.database_name
    import capo_glue.types.description_string
    import capo_glue.types.materialized_view_refresh_state
    import capo_glue.types.materialized_view_refresh_type
    import capo_glue.types.non_negative_double
    import capo_glue.types.role
    import capo_glue.types.table_name
    import capo_glue.types.timestamp
    import capo_glue.types.uui_dv4


class MaterializedViewRefreshTaskRun(TypedDict, closed=True):
    customer_id: NotRequired["capo_glue.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID.</p>"""
    materialized_view_refresh_task_run_id: NotRequired["capo_glue.types.uui_dv4.UUIDv4"]
    """<p>The identifier of the materialized view refresh task run.</p>"""
    database_name: NotRequired["capo_glue.types.database_name.DatabaseName"]
    """<p>The database where the table resides.</p>"""
    table_name: NotRequired["capo_glue.types.table_name.TableName"]
    """<p>The name of the materialized view.</p>"""
    catalog_id: NotRequired["capo_glue.types.catalog_id_string.CatalogIdString"]
    """<p>The ID of the Data Catalog where the table resides. If none is supplied, the account ID is used by default.</p>"""
    role: NotRequired["capo_glue.types.role.Role"]
    """<p>The IAM role that the service assumes to run the materialized view refresh task.</p>"""
    status: NotRequired[
        "capo_glue.types.materialized_view_refresh_state.MaterializedViewRefreshState"
    ]
    """<p>The status of the task run.</p>"""
    creation_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The time that this task was created.</p>"""
    last_updated: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The last point in time when this task was modified.</p>"""
    start_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The start time of the task.</p>"""
    end_time: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The end time of the task.</p>"""
    error_message: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>The error message for the job.</p>"""
    dpu_seconds: "capo_glue.types.non_negative_double.NonNegativeDouble"
    """<p>The calculated DPU usage in seconds for all autoscaled workers.</p>"""
    refresh_type: NotRequired[
        "capo_glue.types.materialized_view_refresh_type.MaterializedViewRefreshType"
    ]
    """<p>The type of the refresh task run. Either FULL or INCREMENTAL.</p>"""
    processed_bytes: NotRequired["capo_glue.types.byte_count.ByteCount"]
    """<p>The number of bytes the refresh task run has scanned to refresh the materialized view.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MaterializedViewRefreshTaskRun:
    out: MaterializedViewRefreshTaskRun = {}  # type: ignore[typeddict-item]
    if data.get("CustomerId") is not None:
        out["customer_id"] = data["CustomerId"]
    if data.get("MaterializedViewRefreshTaskRunId") is not None:
        out["materialized_view_refresh_task_run_id"] = data[
            "MaterializedViewRefreshTaskRunId"
        ]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("CatalogId") is not None:
        out["catalog_id"] = data["CatalogId"]
    if data.get("Role") is not None:
        out["role"] = data["Role"]
    if data.get("Status") is not None:
        import capo_glue.types.materialized_view_refresh_state

        out["status"] = (
            capo_glue.types.materialized_view_refresh_state._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_glue.types.timestamp

        out["creation_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastUpdated") is not None:
        import capo_glue.types.timestamp

        out["last_updated"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["LastUpdated"]
        )
    if data.get("StartTime") is not None:
        import capo_glue.types.timestamp

        out["start_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_glue.types.timestamp

        out["end_time"] = capo_glue.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("DPUSeconds") is not None:
        out["dpu_seconds"] = float(data["DPUSeconds"])
    else:
        out["dpu_seconds"] = 0
    if data.get("RefreshType") is not None:
        import capo_glue.types.materialized_view_refresh_type

        out["refresh_type"] = (
            capo_glue.types.materialized_view_refresh_type._deserialize_aws_json_1_1(
                data["RefreshType"]
            )
        )
    if data.get("ProcessedBytes") is not None:
        out["processed_bytes"] = data["ProcessedBytes"]
    return out
