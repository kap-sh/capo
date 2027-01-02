"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RouterOutputFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconnect.types.router_output_filter

RouterOutputFilterList: TypeAlias = list[
    "capo_mediaconnect.types.router_output_filter.RouterOutputFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouterOutputFilterList) -> list:
    import capo_mediaconnect.types.router_output_filter

    out: list = []
    for item in value:
        out.append(capo_mediaconnect.types.router_output_filter._serialize_json(item))
    return out
