"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#ResourceReference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.name
    import capo_lex_model_building_service.types.version


class ResourceReference(TypedDict, closed=True):
    name: NotRequired["capo_lex_model_building_service.types.name.Name"]
    """<p>The name of the resource that is using the resource that you are trying to delete.</p>"""
    version: NotRequired["capo_lex_model_building_service.types.version.Version"]
    """<p>The version of the resource that is using the resource that you are trying to delete.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceReference:
    out: ResourceReference = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("version") is not None:
        out["version"] = data["version"]
    return out
