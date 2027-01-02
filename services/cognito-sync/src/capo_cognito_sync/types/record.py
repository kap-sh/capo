"""Generated from Smithy shape ``com.amazonaws.cognitosync#Record``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.date
    import capo_cognito_sync.types.long
    import capo_cognito_sync.types.record_key
    import capo_cognito_sync.types.record_value
    import capo_cognito_sync.types.string


class Record(TypedDict, closed=True):
    key: NotRequired["capo_cognito_sync.types.record_key.RecordKey"]
    """The key for the record."""
    value: NotRequired["capo_cognito_sync.types.record_value.RecordValue"]
    """The value for the record."""
    sync_count: NotRequired["capo_cognito_sync.types.long.Long"]
    """The server sync count for this record."""
    last_modified_date: NotRequired["capo_cognito_sync.types.date.Date"]
    """The date on which the record was last modified."""
    last_modified_by: NotRequired["capo_cognito_sync.types.string.String"]
    """The user/device that made the last change to this record."""
    device_last_modified_date: NotRequired["capo_cognito_sync.types.date.Date"]
    """The last modified date of the client device."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Record:
    out: Record = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("SyncCount") is not None:
        out["sync_count"] = data["SyncCount"]
    if data.get("LastModifiedDate") is not None:
        import capo_cognito_sync.types.date

        out["last_modified_date"] = capo_cognito_sync.types.date._deserialize_json(
            data["LastModifiedDate"]
        )
    if data.get("LastModifiedBy") is not None:
        out["last_modified_by"] = data["LastModifiedBy"]
    if data.get("DeviceLastModifiedDate") is not None:
        import capo_cognito_sync.types.date

        out["device_last_modified_date"] = (
            capo_cognito_sync.types.date._deserialize_json(
                data["DeviceLastModifiedDate"]
            )
        )
    return out
