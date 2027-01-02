"""Generated from Smithy shape ``com.amazonaws.greengrass#CreateCoreDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string
    import capo_greengrass.types.core_definition_version
    import capo_greengrass.types.tags


class CreateCoreDefinitionRequest(TypedDict, closed=True):
    amzn_client_token: NotRequired["capo_greengrass.types.__string.__string"]
    """A client token used to correlate requests and responses."""
    initial_version: NotRequired[
        "capo_greengrass.types.core_definition_version.CoreDefinitionVersion"
    ]
    """Information about the initial version of the core definition."""
    name: NotRequired["capo_greengrass.types.__string.__string"]
    """The name of the core definition."""
    tags: NotRequired["capo_greengrass.types.tags.Tags"]
    """Tag(s) to add to the new resource."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCoreDefinitionRequest) -> dict:
    out: dict = {}
    if "initial_version" in value:
        import capo_greengrass.types.core_definition_version

        out["InitialVersion"] = (
            capo_greengrass.types.core_definition_version._serialize_json(
                value["initial_version"]
            )
        )
    if "name" in value:
        out["Name"] = value["name"]
    if "tags" in value:
        import capo_greengrass.types.tags

        out["tags"] = capo_greengrass.types.tags._serialize_json(value["tags"])
    return out
