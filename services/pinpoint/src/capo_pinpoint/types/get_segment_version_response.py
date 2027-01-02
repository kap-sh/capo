"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetSegmentVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.segment_response


class GetSegmentVersionResponse(TypedDict, closed=True):
    segment_response: NotRequired[
        "capo_pinpoint.types.segment_response.SegmentResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSegmentVersionResponse:
    out: GetSegmentVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("SegmentResponse") is not None:
        import capo_pinpoint.types.segment_response

        out["segment_response"] = (
            capo_pinpoint.types.segment_response._deserialize_json(
                data["SegmentResponse"]
            )
        )
    return out
