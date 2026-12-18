"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateCoreDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateCoreDefinitionRequest(TypedDict, closed=True):
    core_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the core definition."""
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the definition."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateCoreDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_json(data: dict) -> UpdateCoreDefinitionRequest:
    out: UpdateCoreDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("CoreDefinitionId") is not None:
        out["core_definition_id"] = data["CoreDefinitionId"]
    else:
        out["core_definition_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
