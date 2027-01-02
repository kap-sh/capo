"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#LeftExpression``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.metadata_key


class LeftExpressionMetadataKeyMember(TypedDict, closed=True):
    metadataKey: "capo_bedrock_agentcore.types.metadata_key.MetadataKey"


LeftExpression: TypeAlias = LeftExpressionMetadataKeyMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: LeftExpression) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"LeftExpression: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "metadataKey" in value:
        return {"metadataKey": value["metadataKey"]}
    else:
        raise SerializationError("LeftExpression: no variant present")
