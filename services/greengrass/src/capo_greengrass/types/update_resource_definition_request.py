"""Generated from Smithy shape ``com.amazonaws.greengrass#UpdateResourceDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class UpdateResourceDefinitionRequest(TypedDict, closed=True):
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the definition."""
    resource_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the resource definition."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateResourceDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def deserialize_json(data: dict) -> UpdateResourceDefinitionRequest:
    out: UpdateResourceDefinitionRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("ResourceDefinitionId") is not None:
        out["resource_definition_id"] = data["ResourceDefinitionId"]
    else:
        out["resource_definition_id"] = ""
    return out
