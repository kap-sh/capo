"""Generated from Smithy shape ``com.amazonaws.cognitosync#ListRecordsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.boolean
    import capo_cognito_sync.types.integer
    import capo_cognito_sync.types.long
    import capo_cognito_sync.types.merged_dataset_name_list
    import capo_cognito_sync.types.record_list
    import capo_cognito_sync.types.string


class ListRecordsResponse(TypedDict, closed=True):
    records: NotRequired["capo_cognito_sync.types.record_list.RecordList"]
    """A list of all records."""
    next_token: NotRequired["capo_cognito_sync.types.string.String"]
    """A pagination token for obtaining the next page of results."""
    count: "capo_cognito_sync.types.integer.Integer"
    """Total number of records."""
    dataset_sync_count: NotRequired["capo_cognito_sync.types.long.Long"]
    """Server sync count for this dataset."""
    last_modified_by: NotRequired["capo_cognito_sync.types.string.String"]
    """The user/device that made the last change to this record."""
    merged_dataset_names: NotRequired[
        "capo_cognito_sync.types.merged_dataset_name_list.MergedDatasetNameList"
    ]
    """Names of merged datasets."""
    dataset_exists: "capo_cognito_sync.types.boolean.Boolean"
    """Indicates whether the dataset exists."""
    dataset_deleted_after_requested_sync_count: (
        "capo_cognito_sync.types.boolean.Boolean"
    )
    """A boolean value specifying whether to delete the dataset locally."""
    sync_session_token: NotRequired["capo_cognito_sync.types.string.String"]
    """A token containing a session ID, identity ID, and expiration."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecordsResponse:
    out: ListRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Records") is not None:
        import capo_cognito_sync.types.record_list

        out["records"] = capo_cognito_sync.types.record_list._deserialize_json(
            data["Records"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("DatasetSyncCount") is not None:
        out["dataset_sync_count"] = data["DatasetSyncCount"]
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    if data.get("MergedDatasetNames") is not None:
        import capo_cognito_sync.types.merged_dataset_name_list

        out["merged_dataset_names"] = (
            capo_cognito_sync.types.merged_dataset_name_list._deserialize_json(
                data["MergedDatasetNames"]
            )
        )
    if data.get("DatasetExists") is not None:
        out["dataset_exists"] = data["DatasetExists"]
    else:
        out["dataset_exists"] = False
    if data.get("DatasetDeletedAfterRequestedSyncCount") is not None:
        out["dataset_deleted_after_requested_sync_count"] = data[
            "DatasetDeletedAfterRequestedSyncCount"
        ]
    else:
        out["dataset_deleted_after_requested_sync_count"] = False
    if data.get("SyncSessionToken") is not None:
        out["sync_session_token"] = data["SyncSessionToken"]
    return out
