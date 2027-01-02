"""Generated from Smithy shape ``com.amazonaws.drs#CreateSourceNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.source_network_id


class CreateSourceNetworkResponse(TypedDict, closed=True):
    source_network_id: NotRequired["capo_drs.types.source_network_id.SourceNetworkID"]
    """<p>ID of the created Source Network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateSourceNetworkResponse:
    out: CreateSourceNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("sourceNetworkID") is not None:
        out["source_network_id"] = data["sourceNetworkID"]
    return out
