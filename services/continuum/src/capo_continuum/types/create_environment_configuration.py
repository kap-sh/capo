"""Generated from Smithy shape ``com.amazonaws.continuum#CreateEnvironmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.create_code_configuration
    import capo_continuum.types.pentest_configuration_input


class CreateEnvironmentConfiguration(TypedDict, closed=True):
    code_configuration: NotRequired[
        "capo_continuum.types.create_code_configuration.CreateCodeConfiguration"
    ]
    """<p>The code Configuration.</p>"""
    pentest_configuration: NotRequired[
        "capo_continuum.types.pentest_configuration_input.PentestConfigurationInput"
    ]
    """<p>Configuration for pentesting. An empty object is rejected.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateEnvironmentConfiguration) -> dict:
    out: dict = {}
    if "code_configuration" in value:
        import capo_continuum.types.create_code_configuration

        out["codeConfiguration"] = (
            capo_continuum.types.create_code_configuration.serialize_json(
                value["code_configuration"]
            )
        )
    if "pentest_configuration" in value:
        import capo_continuum.types.pentest_configuration_input

        out["pentestConfiguration"] = (
            capo_continuum.types.pentest_configuration_input.serialize_json(
                value["pentest_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateEnvironmentConfiguration:
    out: CreateEnvironmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("codeConfiguration") is not None:
        import capo_continuum.types.create_code_configuration

        out["code_configuration"] = (
            capo_continuum.types.create_code_configuration.deserialize_json(
                data["codeConfiguration"]
            )
        )
    if data.get("pentestConfiguration") is not None:
        import capo_continuum.types.pentest_configuration_input

        out["pentest_configuration"] = (
            capo_continuum.types.pentest_configuration_input.deserialize_json(
                data["pentestConfiguration"]
            )
        )
    return out
