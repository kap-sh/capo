"""Generated from Smithy shape ``com.amazonaws.omics#DeleteRunCacheRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_cache_id


class DeleteRunCacheRequest(TypedDict, closed=True):
    id: "capo_omics.types.run_cache_id.RunCacheId"
    """<p>Run cache identifier for the cache you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRunCacheRequest) -> dict:
    out: dict = {}
    return out
