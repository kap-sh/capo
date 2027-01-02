"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetAvailableModuleVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.module_id
    import capo_rtbfabric.types.semantic_version


class GetAvailableModuleVersionRequest(TypedDict, closed=True):
    module_id: "capo_rtbfabric.types.module_id.ModuleId"
    """<p>The module's ID.</p>"""
    version: "capo_rtbfabric.types.semantic_version.SemanticVersion"
    """<p>The version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAvailableModuleVersionRequest) -> dict:
    out: dict = {}
    return out
