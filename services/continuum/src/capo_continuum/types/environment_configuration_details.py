"""Generated from Smithy shape ``com.amazonaws.continuum#EnvironmentConfigurationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.code_configuration_details
    import capo_continuum.types.pentest_configuration_details


class EnvironmentConfigurationDetails(TypedDict, closed=True):
    code_configuration: NotRequired[
        "capo_continuum.types.code_configuration_details.CodeConfigurationDetails"
    ]
    """<p>The code Configuration.</p>"""
    pentest_configuration: NotRequired[
        "capo_continuum.types.pentest_configuration_details.PentestConfigurationDetails"
    ]
    """<p>The environment's pentest configuration. Omitted when the environment has no pentest configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentConfigurationDetails:
    out: EnvironmentConfigurationDetails = {}  # type: ignore[typeddict-item]
    if data.get("codeConfiguration") is not None:
        import capo_continuum.types.code_configuration_details

        out["code_configuration"] = (
            capo_continuum.types.code_configuration_details._deserialize_json(
                data["codeConfiguration"]
            )
        )
    if data.get("pentestConfiguration") is not None:
        import capo_continuum.types.pentest_configuration_details

        out["pentest_configuration"] = (
            capo_continuum.types.pentest_configuration_details._deserialize_json(
                data["pentestConfiguration"]
            )
        )
    return out
