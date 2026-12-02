"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteEnvironmentVariablesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.environment_name
    import capo_amplifygen3.types.environment_variable_key_list


class DeleteEnvironmentVariablesRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    environment_name: "capo_amplifygen3.types.environment_name.EnvironmentName"
    """<p>The name of the environment.</p>"""
    keys: "capo_amplifygen3.types.environment_variable_key_list.EnvironmentVariableKeyList"
    """<p>The keys of the environment variables to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteEnvironmentVariablesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteEnvironmentVariablesRequest:
    out: DeleteEnvironmentVariablesRequest = {}  # type: ignore[typeddict-item]
    return out
