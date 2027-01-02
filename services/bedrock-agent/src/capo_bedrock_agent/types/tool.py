"""Generated from Smithy shape ``com.amazonaws.bedrockagent#Tool``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError, SerializationError
from capo_bedrock_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent.types.cache_point_block
    import capo_bedrock_agent.types.tool_specification


class ToolToolSpecMember(TypedDict, closed=True):
    toolSpec: "capo_bedrock_agent.types.tool_specification.ToolSpecification"


class ToolCachePointMember(TypedDict, closed=True):
    cachePoint: "capo_bedrock_agent.types.cache_point_block.CachePointBlock"


Tool: TypeAlias = ToolToolSpecMember | ToolCachePointMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: Tool) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Tool: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "toolSpec" in value:
        import capo_bedrock_agent.types.tool_specification

        return {
            "toolSpec": capo_bedrock_agent.types.tool_specification._serialize_json(
                value["toolSpec"]
            )
        }
    elif "cachePoint" in value:
        import capo_bedrock_agent.types.cache_point_block

        return {
            "cachePoint": capo_bedrock_agent.types.cache_point_block._serialize_json(
                value["cachePoint"]
            )
        }
    else:
        raise SerializationError("Tool: no variant present")


def _deserialize_json(data: dict) -> Tool:
    if data.get("toolSpec") is not None:
        import capo_bedrock_agent.types.tool_specification

        return {
            "toolSpec": capo_bedrock_agent.types.tool_specification._deserialize_json(
                data["toolSpec"]
            )
        }
    elif data.get("cachePoint") is not None:
        import capo_bedrock_agent.types.cache_point_block

        return {
            "cachePoint": capo_bedrock_agent.types.cache_point_block._deserialize_json(
                data["cachePoint"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Tool: no recognized variant key")
