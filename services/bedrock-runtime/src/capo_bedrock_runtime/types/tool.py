"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#Tool``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.cache_point_block
    import capo_bedrock_runtime.types.system_tool
    import capo_bedrock_runtime.types.tool_specification


class ToolToolSpecMember(TypedDict, closed=True):
    toolSpec: "capo_bedrock_runtime.types.tool_specification.ToolSpecification"


class ToolSystemToolMember(TypedDict, closed=True):
    systemTool: "capo_bedrock_runtime.types.system_tool.SystemTool"


class ToolCachePointMember(TypedDict, closed=True):
    cachePoint: "capo_bedrock_runtime.types.cache_point_block.CachePointBlock"


Tool: TypeAlias = (
    ToolToolSpecMember
    | ToolSystemToolMember
    | ToolCachePointMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Tool) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Tool: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "toolSpec" in value:
        import capo_bedrock_runtime.types.tool_specification

        return {
            "toolSpec": capo_bedrock_runtime.types.tool_specification._serialize_json(
                value["toolSpec"]
            )
        }
    elif "systemTool" in value:
        import capo_bedrock_runtime.types.system_tool

        return {
            "systemTool": capo_bedrock_runtime.types.system_tool._serialize_json(
                value["systemTool"]
            )
        }
    elif "cachePoint" in value:
        import capo_bedrock_runtime.types.cache_point_block

        return {
            "cachePoint": capo_bedrock_runtime.types.cache_point_block._serialize_json(
                value["cachePoint"]
            )
        }
    else:
        raise SerializationError("Tool: no variant present")
