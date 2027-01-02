"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ClaimMatchValueType``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.match_value_string
    import capo_bedrock_agentcore_control.types.match_value_string_list


class ClaimMatchValueTypeMatchValueStringMember(TypedDict, closed=True):
    matchValueString: (
        "capo_bedrock_agentcore_control.types.match_value_string.MatchValueString"
    )


class ClaimMatchValueTypeMatchValueStringListMember(TypedDict, closed=True):
    matchValueStringList: "capo_bedrock_agentcore_control.types.match_value_string_list.MatchValueStringList"


ClaimMatchValueType: TypeAlias = (
    ClaimMatchValueTypeMatchValueStringMember
    | ClaimMatchValueTypeMatchValueStringListMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ClaimMatchValueType) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClaimMatchValueType: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "matchValueString" in value:
        return {"matchValueString": value["matchValueString"]}
    elif "matchValueStringList" in value:
        import capo_bedrock_agentcore_control.types.match_value_string_list

        return {
            "matchValueStringList": capo_bedrock_agentcore_control.types.match_value_string_list._serialize_json(
                value["matchValueStringList"]
            )
        }
    else:
        raise SerializationError("ClaimMatchValueType: no variant present")


def _deserialize_json(data: dict) -> ClaimMatchValueType:
    if data.get("matchValueString") is not None:
        return {"matchValueString": data["matchValueString"]}
    elif data.get("matchValueStringList") is not None:
        import capo_bedrock_agentcore_control.types.match_value_string_list

        return {
            "matchValueStringList": capo_bedrock_agentcore_control.types.match_value_string_list._deserialize_json(
                data["matchValueStringList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ClaimMatchValueType: no recognized variant key")
