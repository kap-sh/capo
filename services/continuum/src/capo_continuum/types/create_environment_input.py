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
def serialize_json(value: CreateEnvironmentInput) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "configuration" in value:
        import capo_continuum.types.create_environment_configuration

        out["configuration"] = (
            capo_continuum.types.create_environment_configuration.serialize_json(
                value["configuration"]
            )
        )
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateEnvironmentInput:
    out: CreateEnvironmentInput = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("configuration") is not None:
        import capo_continuum.types.create_environment_configuration

        out["configuration"] = (
            capo_continuum.types.create_environment_configuration.deserialize_json(
                data["configuration"]
            )
        )
    if data.get("tags") is not None:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map.deserialize_json(data["tags"])
    return out
