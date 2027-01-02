"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetSegmentVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.segments_response


class GetSegmentVersionsResponse(TypedDict, closed=True):
    segments_response: NotRequired[
        "capo_pinpoint.types.segments_response.SegmentsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSegmentVersionsResponse:
    out: GetSegmentVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SegmentsResponse") is not None:
        import capo_pinpoint.types.segments_response

        out["segments_response"] = (
            capo_pinpoint.types.segments_response._deserialize_json(
                data["SegmentsResponse"]
            )
        )
    return out
