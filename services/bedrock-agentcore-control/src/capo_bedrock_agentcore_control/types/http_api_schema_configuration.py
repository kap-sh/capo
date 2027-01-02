"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HttpApiSchemaConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.api_schema_configuration


class HttpApiSchemaConfiguration(TypedDict, closed=True):
    source: "capo_bedrock_agentcore_control.types.api_schema_configuration.ApiSchemaConfiguration"


# --- restJson1 ser/de ---
def _serialize_json(value: HttpApiSchemaConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.api_schema_configuration

    out["source"] = (
        capo_bedrock_agentcore_control.types.api_schema_configuration._serialize_json(
            value["source"]
        )
    )
    return out


def _deserialize_json(data: dict) -> HttpApiSchemaConfiguration:
    out: HttpApiSchemaConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_bedrock_agentcore_control.types.api_schema_configuration

        out["source"] = (
            capo_bedrock_agentcore_control.types.api_schema_configuration._deserialize_json(
                data["source"]
            )
        )
    else:
        out["source"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: HttpApiSchemaConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source" in value:
        import capo_bedrock_agentcore_control.types.api_schema_configuration

        out["source"] = (
            capo_bedrock_agentcore_control.types.api_schema_configuration._redact_sensitive(
                value["source"]
            )
        )
    return out
