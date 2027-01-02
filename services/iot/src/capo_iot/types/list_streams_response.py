"""Generated from Smithy shape ``com.amazonaws.iot#ListStreamsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.streams_summary


class ListStreamsResponse(TypedDict, closed=True):
    streams: NotRequired["capo_iot.types.streams_summary.StreamsSummary"]
    """<p>A list of streams.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>A token used to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListStreamsResponse:
    out: ListStreamsResponse = {}  # type: ignore[typeddict-item]
    if data.get("streams") is not None:
        import capo_iot.types.streams_summary

        out["streams"] = capo_iot.types.streams_summary._deserialize_json(
            data["streams"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
