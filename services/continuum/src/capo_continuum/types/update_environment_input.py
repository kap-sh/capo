"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_id
    import capo_continuum.types.environment_name
    import capo_continuum.types.update_environment_configuration


class UpdateEnvironmentInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    name: NotRequired["capo_continuum.types.environment_name.EnvironmentName"]
    """<p>The name of the resource.</p>"""
    configuration: NotRequired[
        "capo_continuum.types.update_environment_configuration.UpdateEnvironmentConfiguration"
    ]
    """<p>The configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateEnvironmentInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "configuration" in value:
        import capo_continuum.types.update_environment_configuration

        out["configuration"] = (
            capo_continuum.types.update_environment_configuration._serialize_json(
                value["configuration"]
            )
        )
    return out
