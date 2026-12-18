"""Generated from Smithy shape ``com.amazonaws.omics#GetRunCacheRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_cache_id


class GetRunCacheRequest(TypedDict, closed=True):
    id: "capo_omics.types.run_cache_id.RunCacheId"
    """<p>The identifier of the run cache to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRunCacheRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRunCacheRequest:
    out: GetRunCacheRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
