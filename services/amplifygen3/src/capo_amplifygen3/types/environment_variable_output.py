"""Generated from Smithy shape ``com.amazonaws.amplifygen3#EnvironmentVariableOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_variable_comment
    import capo_amplifygen3.types.environment_variable_key
    import capo_amplifygen3.types.environment_variable_scope
    import capo_amplifygen3.types.environment_variable_source_integration_arn
    import capo_amplifygen3.types.environment_variable_type
    import capo_amplifygen3.types.environment_variable_value


class EnvironmentVariableOutput(TypedDict, closed=True):
    key: "capo_amplifygen3.types.environment_variable_key.EnvironmentVariableKey"
    """<p>The key of the environment variable.</p>"""
    value: NotRequired[
        "capo_amplifygen3.types.environment_variable_value.EnvironmentVariableValue"
    ]
    """<p>The value of the environment variable. Omitted for secrets.</p>"""
    type: "capo_amplifygen3.types.environment_variable_type.EnvironmentVariableType"
    """<p>The type of the environment variable.</p>"""
    comment: NotRequired[
        "capo_amplifygen3.types.environment_variable_comment.EnvironmentVariableComment"
    ]
    """<p>An optional comment describing the environment variable.</p>"""
    source_integration_arn: NotRequired[
        "capo_amplifygen3.types.environment_variable_source_integration_arn.EnvironmentVariableSourceIntegrationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the integration that provides this environment variable, if any.</p>"""
    scope: NotRequired[
        "capo_amplifygen3.types.environment_variable_scope.EnvironmentVariableScope"
    ]
    """<p>The scope where the environment variable is available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: EnvironmentVariableOutput) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    import capo_amplifygen3.types.environment_variable_type

    out["Type"] = capo_amplifygen3.types.environment_variable_type.serialize_json(
        value["type"]
    )
    if "comment" in value:
        out["Comment"] = value["comment"]
    if "source_integration_arn" in value:
        out["SourceIntegrationArn"] = value["source_integration_arn"]
    if "scope" in value:
        import capo_amplifygen3.types.environment_variable_scope

        out["Scope"] = capo_amplifygen3.types.environment_variable_scope.serialize_json(
            value["scope"]
        )
    return out


def deserialize_json(data: dict) -> EnvironmentVariableOutput:
    out: EnvironmentVariableOutput = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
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
    if data.get("SourceIntegrationArn") is not None:
        out["source_integration_arn"] = data["SourceIntegrationArn"]
    if data.get("Scope") is not None:
        import capo_amplifygen3.types.environment_variable_scope

        out["scope"] = (
            capo_amplifygen3.types.environment_variable_scope.deserialize_json(
                data["Scope"]
            )
        )
    return out


def redact_sensitive(value: EnvironmentVariableOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    return out
