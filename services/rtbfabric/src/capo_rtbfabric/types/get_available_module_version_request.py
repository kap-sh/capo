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
def serialize_json(value: GetAvailableModuleVersionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAvailableModuleVersionRequest:
    out: GetAvailableModuleVersionRequest = {}  # type: ignore[typeddict-item]
    if data.get("moduleId") is not None:
        out["module_id"] = data["moduleId"]
    else:
        out["module_id"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    return out
