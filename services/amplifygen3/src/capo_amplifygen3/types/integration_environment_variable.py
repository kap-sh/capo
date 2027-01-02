"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationEnvironmentVariable``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_key
    import capo_amplifygen3.types.environment_variable_type
    import capo_amplifygen3.types.environment_variable_value


class IntegrationEnvironmentVariable(TypedDict, closed=True):
    key: "capo_amplifygen3.types.environment_variable_key.EnvironmentVariableKey"
    """<p>The key of the environment variable.</p>"""
    key_override: NotRequired[
        "capo_amplifygen3.types.environment_variable_key.EnvironmentVariableKey"
    ]
    """<p>An alternate key to expose the environment variable under in your environment.</p>"""
    value: NotRequired[
        "capo_amplifygen3.types.environment_variable_value.EnvironmentVariableValue"
    ]
    """<p>The value of the environment variable. Omitted for secrets.</p>"""
    type: NotRequired[
        "capo_amplifygen3.types.environment_variable_type.EnvironmentVariableType"
    ]
    """<p>The type of the environment variable.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IntegrationEnvironmentVariable:
    out: IntegrationEnvironmentVariable = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("KeyOverride") is not None:
        out["key_override"] = data["KeyOverride"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Type") is not None:
        import capo_amplifygen3.types.environment_variable_type

        out["type"] = (
            capo_amplifygen3.types.environment_variable_type._deserialize_json(
                data["Type"]
            )
        )
    return out


def _redact_sensitive(value: IntegrationEnvironmentVariable) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
