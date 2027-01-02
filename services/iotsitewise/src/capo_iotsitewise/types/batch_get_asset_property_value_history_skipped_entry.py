"""Generated from Smithy shape ``com.amazonaws.iotsitewise#BatchGetAssetPropertyValueHistorySkippedEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.batch_entry_completion_status
    import capo_iotsitewise.types.batch_get_asset_property_value_history_error_info
    import capo_iotsitewise.types.entry_id


class BatchGetAssetPropertyValueHistorySkippedEntry(TypedDict, closed=True):
    entry_id: "capo_iotsitewise.types.entry_id.EntryId"
    """<p>The ID of the entry.</p>"""
    completion_status: "capo_iotsitewise.types.batch_entry_completion_status.BatchEntryCompletionStatus"
    """<p>The completion status of each entry that is associated with the <a href="https://docs.aws.amazon.com/iot-sitewise/latest/APIReference/API_BatchGetAssetPropertyValueHistory.html">BatchGetAssetPropertyValueHistory</a> API.</p>"""
    error_info: NotRequired[
        "capo_iotsitewise.types.batch_get_asset_property_value_history_error_info.BatchGetAssetPropertyValueHistoryErrorInfo"
    ]
    """<p>The error information, such as the error code and the timestamp.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetAssetPropertyValueHistorySkippedEntry:
    out: BatchGetAssetPropertyValueHistorySkippedEntry = {}  # type: ignore[typeddict-item]
    if data.get("entryId") is not None:
        out["entry_id"] = data["entryId"]
    else:
        out["entry_id"] = ""
    if data.get("completionStatus") is not None:
        import capo_iotsitewise.types.batch_entry_completion_status

        out["completion_status"] = (
            capo_iotsitewise.types.batch_entry_completion_status._deserialize_json(
                data["completionStatus"]
            )
        )
    else:
        import typing

        out["completion_status"] = typing.cast(
            "capo_iotsitewise.types.batch_entry_completion_status.BatchEntryCompletionStatus",
            "",
        )
    if data.get("errorInfo") is not None:
        import capo_iotsitewise.types.batch_get_asset_property_value_history_error_info

        out["error_info"] = (
            capo_iotsitewise.types.batch_get_asset_property_value_history_error_info._deserialize_json(
                data["errorInfo"]
            )
        )
    return out
