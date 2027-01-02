"""Generated from Smithy shape ``com.amazonaws.continuum#CreateEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.create_environment_configuration
    import capo_continuum.types.environment_name
    import capo_continuum.types.tag_map


class CreateEnvironmentInput(TypedDict, closed=True):
    name: "capo_continuum.types.environment_name.EnvironmentName"
    """<p>The name of the resource.</p>"""
    configuration: NotRequired[
        "capo_continuum.types.create_environment_configuration.CreateEnvironmentConfiguration"
    ]
    """<p>The configuration.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """Tags to add to the environment when it is created."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEnvironmentInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "configuration" in value:
        import capo_continuum.types.create_environment_configuration

        out["configuration"] = (
            capo_continuum.types.create_environment_configuration._serialize_json(
                value["configuration"]
            )
        )
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map._serialize_json(value["tags"])
    return out
