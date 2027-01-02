"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#RightExpression``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.metadata_value


class RightExpressionMetadataValueMember(TypedDict, closed=True):
    metadataValue: "capo_bedrock_agentcore.types.metadata_value.MetadataValue"


RightExpression: TypeAlias = RightExpressionMetadataValueMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: RightExpression) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RightExpression: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "metadataValue" in value:
        import capo_bedrock_agentcore.types.metadata_value

        return {
            "metadataValue": capo_bedrock_agentcore.types.metadata_value._serialize_json(
                value["metadataValue"]
            )
        }
    else:
        raise SerializationError("RightExpression: no variant present")
