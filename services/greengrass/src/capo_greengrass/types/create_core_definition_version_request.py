"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateCoreDefinitionVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__list_of_core
    import capo_greengrass.types.__string


class CreateCoreDefinitionVersionRequest(TypedDict, closed=True):
    amzn_client_token: NotRequired["capo_greengrass.types.__string.__string"]
    """A client token used to correlate requests and responses."""
    core_definition_id: "capo_greengrass.types.__string.__string"
    """The ID of the core definition."""
    cores: NotRequired["capo_greengrass.types.__list_of_core.__listOfCore"]
    """A list of cores in the core definition version."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCoreDefinitionVersionRequest) -> dict:
    out: dict = {}
    if "cores" in value:
        import capo_greengrass.types.__list_of_core

        out["Cores"] = capo_greengrass.types.__list_of_core._serialize_json(
            value["cores"]
        )
    return out
