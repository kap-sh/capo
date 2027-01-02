"""Generated from Smithy shape ``com.amazonaws.datazone#LineageEventSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.domain_id
    import capo_datazone.types.event_summary
    import capo_datazone.types.lineage_event_identifier
    import capo_datazone.types.lineage_event_processing_status


class LineageEventSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_datazone.types.lineage_event_identifier.LineageEventIdentifier"
    ]
    """<p>The ID of the data lineage event.</p>"""
    domain_id: NotRequired["capo_datazone.types.domain_id.DomainId"]
    """<p>The domain ID of the lineage event.</p>"""
    processing_status: NotRequired[
        "capo_datazone.types.lineage_event_processing_status.LineageEventProcessingStatus"
    ]
    """<p>The processing status of the data lineage event.</p>"""
    event_time: NotRequired["datetime.datetime"]
    """<p>The time of the data lineage event.</p>"""
    event_summary: NotRequired["capo_datazone.types.event_summary.EventSummary"]
    """<p>The summary of the data lineate event.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The user who created the data lineage event.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp at which data lineage event was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LineageEventSummary:
    out: LineageEventSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    if data.get("processingStatus") is not None:
        import capo_datazone.types.lineage_event_processing_status

        out["processing_status"] = (
            capo_datazone.types.lineage_event_processing_status._deserialize_json(
                data["processingStatus"]
            )
        )
    if data.get("eventTime") is not None:
        import capo_datazone.types._prelude.timestamp

        out["event_time"] = capo_datazone.types._prelude.timestamp._deserialize_json(
            data["eventTime"]
        )
    if data.get("eventSummary") is not None:
        import capo_datazone.types.event_summary

        out["event_summary"] = capo_datazone.types.event_summary._deserialize_json(
            data["eventSummary"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    return out
