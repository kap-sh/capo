"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateCodeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_configuration
    import capo_continuum.types.environment_source_configuration


class UpdateCodeConfiguration(TypedDict, closed=True):
    source_configuration: NotRequired[
        "capo_continuum.types.environment_source_configuration.EnvironmentSourceConfiguration"
    ]
    """<p>GA source configuration for code and customer-authored context.</p>"""
    environment_configuration: NotRequired[
        "capo_continuum.types.environment_configuration.EnvironmentConfiguration"
    ]
    """<p>Environment-level operating policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateCodeConfiguration) -> dict:
    out: dict = {}
    if "source_configuration" in value:
        import capo_continuum.types.environment_source_configuration

        out["sourceConfiguration"] = (
            capo_continuum.types.environment_source_configuration._serialize_json(
                value["source_configuration"]
            )
        )
    if "environment_configuration" in value:
        import capo_continuum.types.environment_configuration

        out["environmentConfiguration"] = (
            capo_continuum.types.environment_configuration._serialize_json(
                value["environment_configuration"]
            )
        )
    return out
