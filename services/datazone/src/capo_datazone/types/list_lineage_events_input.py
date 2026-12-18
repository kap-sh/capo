"""Generated from Smithy shape ``com.amazonaws.datazone#ListLineageEventsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.domain_id
    import capo_datazone.types.lineage_event_processing_status
    import capo_datazone.types.max_results
    import capo_datazone.types.pagination_token
    import capo_datazone.types.sort_order


class ListLineageEventsInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the domain where you want to list lineage events.</p>"""
    max_results: NotRequired["capo_datazone.types.max_results.MaxResults"]
    """<p>The maximum number of lineage events to return in a single call to ListLineageEvents. When the number of lineage events to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListLineageEvents to list the next set of lineage events.</p>"""
    timestamp_after: NotRequired["datetime.datetime"]
    """<p>The after timestamp of a lineage event.</p>"""
    timestamp_before: NotRequired["datetime.datetime"]
    """<p>The before timestamp of a lineage event.</p>"""
    processing_status: NotRequired[
        "capo_datazone.types.lineage_event_processing_status.LineageEventProcessingStatus"
    ]
    """<p>The processing status of a lineage event.</p>"""
    sort_order: NotRequired["capo_datazone.types.sort_order.SortOrder"]
    """<p>The sort order of the lineage events.</p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of lineage events is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of lineage events, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageEvents to list the next set of lineage events.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListLineageEventsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListLineageEventsInput:
    out: ListLineageEventsInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("timestampAfter") is not None:
        import capo_datazone.types._prelude.timestamp

        out["timestamp_after"] = (
            capo_datazone.types._prelude.timestamp.deserialize_json(
                data["timestampAfter"]
            )
        )
    if data.get("timestampBefore") is not None:
        import capo_datazone.types._prelude.timestamp

        out["timestamp_before"] = (
            capo_datazone.types._prelude.timestamp.deserialize_json(
                data["timestampBefore"]
            )
        )
    if data.get("processingStatus") is not None:
        import capo_datazone.types.lineage_event_processing_status

        out["processing_status"] = (
            capo_datazone.types.lineage_event_processing_status.deserialize_json(
                data["processingStatus"]
            )
        )
    if data.get("sortOrder") is not None:
        import capo_datazone.types.sort_order

        out["sort_order"] = capo_datazone.types.sort_order.deserialize_json(
            data["sortOrder"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
