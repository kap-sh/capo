"""Generated from Smithy shape ``com.amazonaws.rtbfabric#GetAvailableModuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.module_id


class GetAvailableModuleRequest(TypedDict, closed=True):
    module_id: "capo_rtbfabric.types.module_id.ModuleId"
    """<p>The module's ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetAvailableModuleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetAvailableModuleRequest:
    out: GetAvailableModuleRequest = {}  # type: ignore[typeddict-item]
    if data.get("moduleId") is not None:
        out["module_id"] = data["moduleId"]
    else:
        out["module_id"] = ""
    return out
