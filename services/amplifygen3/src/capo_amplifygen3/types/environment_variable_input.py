"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_comment
    import capo_amplifygen3.types.environment_variable_key
    import capo_amplifygen3.types.environment_variable_scope
    import capo_amplifygen3.types.environment_variable_type
    import capo_amplifygen3.types.environment_variable_value


class EnvironmentVariableInput(TypedDict, closed=True):
    key: "capo_amplifygen3.types.environment_variable_key.EnvironmentVariableKey"
    """<p>The key of the environment variable.</p>"""
    value: "capo_amplifygen3.types.environment_variable_value.EnvironmentVariableValue"
    """<p>The value of the environment variable.</p>"""
    type: "capo_amplifygen3.types.environment_variable_type.EnvironmentVariableType"
    """<p>The type of the environment.</p>"""
    comment: NotRequired[
        "capo_amplifygen3.types.environment_variable_comment.EnvironmentVariableComment"
    ]
    """<p>An optional comment describing the environment variable.</p>"""
    scope: NotRequired[
        "capo_amplifygen3.types.environment_variable_scope.EnvironmentVariableScope"
    ]
    """<p>The scope where the environment variable is available. Valid values are BUILD, RUNTIME, BACKEND, and ALL. The default is ALL.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentVariableInput) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    import capo_amplifygen3.types.environment_variable_type

    out["Type"] = capo_amplifygen3.types.environment_variable_type.serialize_json(
        value["type"]
    )
    if "comment" in value:
        out["Comment"] = value["comment"]
    if "scope" in value:
        import capo_amplifygen3.types.environment_variable_scope

        out["Scope"] = capo_amplifygen3.types.environment_variable_scope.serialize_json(
            value["scope"]
        )
    return out


def deserialize_json(data: dict) -> EnvironmentVariableInput:
    out: EnvironmentVariableInput = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("Type") is not None:
        import capo_amplifygen3.types.environment_variable_type

        out["type"] = capo_amplifygen3.types.environment_variable_type.deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_amplifygen3.types.environment_variable_type.EnvironmentVariableType",
            "",
        )
    if data.get("Comment") is not None:
        out["comment"] = data["Comment"]
    if data.get("Scope") is not None:
        import capo_amplifygen3.types.environment_variable_scope

        out["scope"] = (
            capo_amplifygen3.types.environment_variable_scope.deserialize_json(
                data["Scope"]
            )
        )
    return out


def redact_sensitive(value: EnvironmentVariableInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
