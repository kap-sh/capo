"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetAvailableModuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.module_id


class GetAvailableModuleRequest(TypedDict, closed=True):
    module_id: "capo_rtbfabric.types.module_id.ModuleId"
    """<p>The module's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAvailableModuleRequest) -> dict:
    out: dict = {}
    return out
