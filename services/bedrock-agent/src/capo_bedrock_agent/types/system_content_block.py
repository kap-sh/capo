"""Generated from Smithy shape ``com.amazonaws.bedrockagent#SystemContentBlock``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError, SerializationError
from capo_bedrock_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent.types.cache_point_block
    import capo_bedrock_agent.types.non_empty_string


class SystemContentBlockTextMember(TypedDict, closed=True):
    text: "capo_bedrock_agent.types.non_empty_string.NonEmptyString"


class SystemContentBlockCachePointMember(TypedDict, closed=True):
    cachePoint: "capo_bedrock_agent.types.cache_point_block.CachePointBlock"


SystemContentBlock: TypeAlias = (
    SystemContentBlockTextMember
    | SystemContentBlockCachePointMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SystemContentBlock) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SystemContentBlock: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    elif "cachePoint" in value:
        import capo_bedrock_agent.types.cache_point_block

        return {
            "cachePoint": capo_bedrock_agent.types.cache_point_block._serialize_json(
                value["cachePoint"]
            )
        }
    else:
        raise SerializationError("SystemContentBlock: no variant present")


def _deserialize_json(data: dict) -> SystemContentBlock:
    if data.get("text") is not None:
        return {"text": data["text"]}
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
        raise DeserializationError("SystemContentBlock: no recognized variant key")
