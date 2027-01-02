"""Generated from Smithy shape ``com.amazonaws.location#ApiKeyFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.status


class ApiKeyFilter(TypedDict, closed=True):
    key_status: NotRequired["capo_location.types.status.Status"]
    """<p>Filter on <code>Active</code> or <code>Expired</code> API keys.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ApiKeyFilter) -> dict:
    out: dict = {}
    if "key_status" in value:
        out["KeyStatus"] = value["key_status"]
    return out
