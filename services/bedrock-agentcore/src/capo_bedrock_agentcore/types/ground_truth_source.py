"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GroundTruthSource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.inline_ground_truth


class GroundTruthSourceInlineMember(TypedDict, closed=True):
    inline: "capo_bedrock_agentcore.types.inline_ground_truth.InlineGroundTruth"


GroundTruthSource: TypeAlias = GroundTruthSourceInlineMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: GroundTruthSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GroundTruthSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "inline" in value:
        import capo_bedrock_agentcore.types.inline_ground_truth

        return {
            "inline": capo_bedrock_agentcore.types.inline_ground_truth._serialize_json(
                value["inline"]
            )
        }
    else:
        raise SerializationError("GroundTruthSource: no variant present")
