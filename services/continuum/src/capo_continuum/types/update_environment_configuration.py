"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateEnvironmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.pentest_configuration_input
    import capo_continuum.types.update_code_configuration


class UpdateEnvironmentConfiguration(TypedDict, closed=True):
    code_configuration: NotRequired[
        "capo_continuum.types.update_code_configuration.UpdateCodeConfiguration"
    ]
    """<p>The code Configuration.</p>"""
    pentest_configuration: NotRequired[
        "capo_continuum.types.pentest_configuration_input.PentestConfigurationInput"
    ]
    """<p>Changes to the pentest configuration. Omission or null preserves it. An empty object, or an object whose members are all null, removes it. Each member that is set replaces the stored member; unset members keep their stored values.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateEnvironmentConfiguration) -> dict:
    out: dict = {}
    if "code_configuration" in value:
        import capo_continuum.types.update_code_configuration

        out["codeConfiguration"] = (
            capo_continuum.types.update_code_configuration.serialize_json(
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


def deserialize_json(data: dict) -> UpdateEnvironmentConfiguration:
    out: UpdateEnvironmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("codeConfiguration") is not None:
        import capo_continuum.types.update_code_configuration

        out["code_configuration"] = (
            capo_continuum.types.update_code_configuration.deserialize_json(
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
