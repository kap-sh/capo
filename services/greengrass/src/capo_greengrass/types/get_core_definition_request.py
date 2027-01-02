"""Generated from Smithy shape ``com.amazonaws.greengrass#GetCoreDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetCoreDefinitionRequest(TypedDict, closed=True):
    core_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the core definition."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCoreDefinitionRequest) -> dict:
    out: dict = {}
    return out
