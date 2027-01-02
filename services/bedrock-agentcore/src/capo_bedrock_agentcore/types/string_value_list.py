"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#StringValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.string_list_member_value

StringValueList: TypeAlias = list[
    "capo_bedrock_agentcore.types.string_list_member_value.StringListMemberValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StringValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> StringValueList:
    return [item for item in data if item is not None]
