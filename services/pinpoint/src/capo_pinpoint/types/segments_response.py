"""Generated from Smithy shape ``com.amazonaws.pinpoint#SegmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.list_of_segment_response


class SegmentsResponse(TypedDict, closed=True):
    item: NotRequired[
        "capo_pinpoint.types.list_of_segment_response.ListOfSegmentResponse"
    ]
    """<p>An array of responses, one for each segment that's associated with the application (Segments resource) or each version of a segment that's associated with the application (Segment Versions resource).</p>"""
    next_token: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The string to use in a subsequent request to get the next page of results in a paginated response. This value is null if there are no additional pages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SegmentsResponse:
    out: SegmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Item") is not None:
        import capo_pinpoint.types.list_of_segment_response

        out["item"] = capo_pinpoint.types.list_of_segment_response._deserialize_json(
            data["Item"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
