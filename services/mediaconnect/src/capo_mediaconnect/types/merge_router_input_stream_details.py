"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MergeRouterInputStreamDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.merge_router_input_indexed_stream_details


class MergeRouterInputStreamDetails(TypedDict, closed=True):
    source_index_zero_stream_details: "capo_mediaconnect.types.merge_router_input_indexed_stream_details.MergeRouterInputIndexedStreamDetails"
    """<p>Configuration details for the first source (index 0) in the merge setup.</p>"""
    source_index_one_stream_details: "capo_mediaconnect.types.merge_router_input_indexed_stream_details.MergeRouterInputIndexedStreamDetails"
    """<p>Configuration details for the second source (index 1) in the merge setup.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MergeRouterInputStreamDetails:
    out: MergeRouterInputStreamDetails = {}  # type: ignore[typeddict-item]
    if data.get("sourceIndexZeroStreamDetails") is not None:
        import capo_mediaconnect.types.merge_router_input_indexed_stream_details

        out["source_index_zero_stream_details"] = (
            capo_mediaconnect.types.merge_router_input_indexed_stream_details._deserialize_json(
                data["sourceIndexZeroStreamDetails"]
            )
        )
    else:
        raise DeserializationError(
            "MergeRouterInputStreamDetails.source_index_zero_stream_details required"
        )
    if data.get("sourceIndexOneStreamDetails") is not None:
        import capo_mediaconnect.types.merge_router_input_indexed_stream_details

        out["source_index_one_stream_details"] = (
            capo_mediaconnect.types.merge_router_input_indexed_stream_details._deserialize_json(
                data["sourceIndexOneStreamDetails"]
            )
        )
    else:
        raise DeserializationError(
            "MergeRouterInputStreamDetails.source_index_one_stream_details required"
        )
    return out
