"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PutEnvironmentVariablesRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_variable_input_list


class PutEnvironmentVariablesRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    environment_variables: "capo_amplifygen3.types.environment_variable_input_list.EnvironmentVariableInputList"
    """<p>The environment variables.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutEnvironmentVariablesRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.environment_variable_input_list

    out["EnvironmentVariables"] = (
        capo_amplifygen3.types.environment_variable_input_list._serialize_json(
            value["environment_variables"]
        )
    )
    return out


def _redact_sensitive(value: PutEnvironmentVariablesRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        import capo_amplifygen3.types.environment_variable_input_list

        out["environment_variables"] = (
            capo_amplifygen3.types.environment_variable_input_list._redact_sensitive(
                value["environment_variables"]
            )
        )
    return out
