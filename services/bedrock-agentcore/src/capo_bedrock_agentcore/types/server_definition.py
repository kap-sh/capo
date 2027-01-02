"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ServerDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.inline_content
    import capo_bedrock_agentcore.types.schema_version


class ServerDefinition(TypedDict, closed=True):
    schema_version: NotRequired[
        "capo_bedrock_agentcore.types.schema_version.SchemaVersion"
    ]
    """<p> The schema version of the MCP server configuration. The schema version identifies the format of the server definition content.</p>"""
    inline_content: NotRequired[
        "capo_bedrock_agentcore.types.inline_content.InlineContent"
    ]
    """<p> The inline content of the server definition.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServerDefinition:
    out: ServerDefinition = {}  # type: ignore[typeddict-item]
    if data.get("schemaVersion") is not None:
        out["schema_version"] = data["schemaVersion"]
    if data.get("inlineContent") is not None:
        out["inline_content"] = data["inlineContent"]
    return out
