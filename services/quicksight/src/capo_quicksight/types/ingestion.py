"""Generated from Smithy shape ``com.amazonaws.quicksight#Ingestion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.error_info
    import capo_quicksight.types.ingestion_id
    import capo_quicksight.types.ingestion_request_source
    import capo_quicksight.types.ingestion_request_type
    import capo_quicksight.types.ingestion_status
    import capo_quicksight.types.long
    import capo_quicksight.types.queue_info
    import capo_quicksight.types.row_info
    import capo_quicksight.types.timestamp


class Ingestion(TypedDict, closed=True):
    arn: "capo_quicksight.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    ingestion_id: NotRequired["capo_quicksight.types.ingestion_id.IngestionId"]
    """<p>Ingestion ID.</p>"""
    ingestion_status: "capo_quicksight.types.ingestion_status.IngestionStatus"
    """<p>Ingestion status.</p>"""
    error_info: NotRequired["capo_quicksight.types.error_info.ErrorInfo"]
    """<p>Error information for this ingestion.</p>"""
    row_info: NotRequired["capo_quicksight.types.row_info.RowInfo"]
    queue_info: NotRequired["capo_quicksight.types.queue_info.QueueInfo"]
    created_time: "capo_quicksight.types.timestamp.Timestamp"
    """<p>The time that this ingestion started.</p>"""
    ingestion_time_in_seconds: NotRequired["capo_quicksight.types.long.Long"]
    """<p>The time that this ingestion took, measured in seconds.</p>"""
    ingestion_size_in_bytes: NotRequired["capo_quicksight.types.long.Long"]
    """<p>The size of the data ingested, in bytes.</p>"""
    request_source: NotRequired[
        "capo_quicksight.types.ingestion_request_source.IngestionRequestSource"
    ]
    """<p>Event source for this ingestion.</p>"""
    request_type: NotRequired[
        "capo_quicksight.types.ingestion_request_type.IngestionRequestType"
    ]
    """<p>Type of this ingestion.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Ingestion:
    out: Ingestion = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("IngestionId") is not None:
        out["ingestion_id"] = data["IngestionId"]
    if data.get("IngestionStatus") is not None:
        import capo_quicksight.types.ingestion_status

        out["ingestion_status"] = (
            capo_quicksight.types.ingestion_status._deserialize_json(
                data["IngestionStatus"]
            )
        )
    else:
        import typing

        out["ingestion_status"] = typing.cast(
            "capo_quicksight.types.ingestion_status.IngestionStatus", ""
        )
    if data.get("ErrorInfo") is not None:
        import capo_quicksight.types.error_info

        out["error_info"] = capo_quicksight.types.error_info._deserialize_json(
            data["ErrorInfo"]
        )
    if data.get("RowInfo") is not None:
        import capo_quicksight.types.row_info

        out["row_info"] = capo_quicksight.types.row_info._deserialize_json(
            data["RowInfo"]
        )
    if data.get("QueueInfo") is not None:
        import capo_quicksight.types.queue_info

        out["queue_info"] = capo_quicksight.types.queue_info._deserialize_json(
            data["QueueInfo"]
        )
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    else:
        import datetime

        out["created_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("IngestionTimeInSeconds") is not None:
        out["ingestion_time_in_seconds"] = data["IngestionTimeInSeconds"]
    if data.get("IngestionSizeInBytes") is not None:
        out["ingestion_size_in_bytes"] = data["IngestionSizeInBytes"]
    if data.get("RequestSource") is not None:
        import capo_quicksight.types.ingestion_request_source

        out["request_source"] = (
            capo_quicksight.types.ingestion_request_source._deserialize_json(
                data["RequestSource"]
            )
        )
    if data.get("RequestType") is not None:
        import capo_quicksight.types.ingestion_request_type

        out["request_type"] = (
            capo_quicksight.types.ingestion_request_type._deserialize_json(
                data["RequestType"]
            )
        )
    return out
