"""Generated from Smithy shape ``com.amazonaws.finspacedata#DataViewSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.boolean
    import capo_finspace_data.types.data_view_arn
    import capo_finspace_data.types.data_view_destination_type_params
    import capo_finspace_data.types.data_view_error_info
    import capo_finspace_data.types.data_view_id
    import capo_finspace_data.types.data_view_status
    import capo_finspace_data.types.dataset_id
    import capo_finspace_data.types.partition_column_list
    import capo_finspace_data.types.sort_column_list
    import capo_finspace_data.types.timestamp_epoch


class DataViewSummary(TypedDict, closed=True):
    data_view_id: NotRequired["capo_finspace_data.types.data_view_id.DataViewId"]
    """<p>The unique identifier for the Dataview.</p>"""
    data_view_arn: NotRequired["capo_finspace_data.types.data_view_arn.DataViewArn"]
    """<p>The ARN identifier of the Dataview.</p>"""
    dataset_id: NotRequired["capo_finspace_data.types.dataset_id.DatasetId"]
    """<p>Th unique identifier for the Dataview Dataset.</p>"""
    as_of_timestamp: NotRequired[
        "capo_finspace_data.types.timestamp_epoch.TimestampEpoch"
    ]
    """<p>Time range to use for the Dataview. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    partition_columns: NotRequired[
        "capo_finspace_data.types.partition_column_list.PartitionColumnList"
    ]
    """<p>Ordered set of column names used to partition data.</p>"""
    sort_columns: NotRequired[
        "capo_finspace_data.types.sort_column_list.SortColumnList"
    ]
    """<p>Columns to be used for sorting the data.</p>"""
    status: NotRequired["capo_finspace_data.types.data_view_status.DataViewStatus"]
    """<p>The status of a Dataview creation.</p> <ul> <li> <p> <code>RUNNING</code> – Dataview creation is running.</p> </li> <li> <p> <code>STARTING</code> – Dataview creation is starting.</p> </li> <li> <p> <code>FAILED</code> – Dataview creation has failed.</p> </li> <li> <p> <code>CANCELLED</code> – Dataview creation has been cancelled.</p> </li> <li> <p> <code>TIMEOUT</code> – Dataview creation has timed out.</p> </li> <li> <p> <code>SUCCESS</code> – Dataview creation has succeeded.</p> </li> <li> <p> <code>PENDING</code> – Dataview creation is pending.</p> </li> <li> <p> <code>FAILED_CLEANUP_FAILED</code> – Dataview creation failed and resource cleanup failed.</p> </li> </ul>"""
    error_info: NotRequired[
        "capo_finspace_data.types.data_view_error_info.DataViewErrorInfo"
    ]
    """<p>The structure with error messages.</p>"""
    destination_type_properties: NotRequired[
        "capo_finspace_data.types.data_view_destination_type_params.DataViewDestinationTypeParams"
    ]
    """<p>Information about the Dataview destination.</p>"""
    auto_update: "capo_finspace_data.types.boolean.Boolean"
    """<p>The flag to indicate Dataview should be updated automatically.</p>"""
    create_time: "capo_finspace_data.types.timestamp_epoch.TimestampEpoch"
    """<p>The timestamp at which the Dataview was created in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    last_modified_time: "capo_finspace_data.types.timestamp_epoch.TimestampEpoch"
    """<p>The last time that a Dataview was modified. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataViewSummary:
    out: DataViewSummary = {}  # type: ignore[typeddict-item]
    if data.get("dataViewId") is not None:
        out["data_view_id"] = data["dataViewId"]
    if data.get("dataViewArn") is not None:
        out["data_view_arn"] = data["dataViewArn"]
    if data.get("datasetId") is not None:
        out["dataset_id"] = data["datasetId"]
    if data.get("asOfTimestamp") is not None:
        out["as_of_timestamp"] = data["asOfTimestamp"]
    if data.get("partitionColumns") is not None:
        import capo_finspace_data.types.partition_column_list

        out["partition_columns"] = (
            capo_finspace_data.types.partition_column_list._deserialize_json(
                data["partitionColumns"]
            )
        )
    if data.get("sortColumns") is not None:
        import capo_finspace_data.types.sort_column_list

        out["sort_columns"] = (
            capo_finspace_data.types.sort_column_list._deserialize_json(
                data["sortColumns"]
            )
        )
    if data.get("status") is not None:
        import capo_finspace_data.types.data_view_status

        out["status"] = capo_finspace_data.types.data_view_status._deserialize_json(
            data["status"]
        )
    if data.get("errorInfo") is not None:
        import capo_finspace_data.types.data_view_error_info

        out["error_info"] = (
            capo_finspace_data.types.data_view_error_info._deserialize_json(
                data["errorInfo"]
            )
        )
    if data.get("destinationTypeProperties") is not None:
        import capo_finspace_data.types.data_view_destination_type_params

        out["destination_type_properties"] = (
            capo_finspace_data.types.data_view_destination_type_params._deserialize_json(
                data["destinationTypeProperties"]
            )
        )
    if data.get("autoUpdate") is not None:
        out["auto_update"] = data["autoUpdate"]
    else:
        out["auto_update"] = False
    if data.get("createTime") is not None:
        out["create_time"] = data["createTime"]
    else:
        out["create_time"] = 0
    if data.get("lastModifiedTime") is not None:
        out["last_modified_time"] = data["lastModifiedTime"]
    else:
        out["last_modified_time"] = 0
    return out
