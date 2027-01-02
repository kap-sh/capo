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
def _serialize_json(value: UpdateResourceDefinitionRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out
