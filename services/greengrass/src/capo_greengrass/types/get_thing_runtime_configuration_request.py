"""Generated from Smithy shape ``com.amazonaws.greengrass#GetThingRuntimeConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class GetThingRuntimeConfigurationRequest(TypedDict, closed=True):
    thing_name: "capo_greengrass.types.__string.__string"
    """The thing name."""


# --- restJson1 ser/de ---
def _serialize_json(value: GetThingRuntimeConfigurationRequest) -> dict:
    out: dict = {}
    return out
