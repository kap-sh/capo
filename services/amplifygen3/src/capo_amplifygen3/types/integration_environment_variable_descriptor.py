"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationEnvironmentVariableDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_key


class IntegrationEnvironmentVariableDescriptor(TypedDict, closed=True):
    key: "capo_amplifygen3.types.environment_variable_key.EnvironmentVariableKey"
    """<p>The key of the environment variable.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationEnvironmentVariableDescriptor) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    return out


def deserialize_json(data: dict) -> IntegrationEnvironmentVariableDescriptor:
    out: IntegrationEnvironmentVariableDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    return out
