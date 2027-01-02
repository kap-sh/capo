"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GroundTruthTurnInput``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember


class GroundTruthTurnInputPromptMember(TypedDict, closed=True):
    prompt: "str"


GroundTruthTurnInput: TypeAlias = GroundTruthTurnInputPromptMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: GroundTruthTurnInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GroundTruthTurnInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "prompt" in value:
        return {"prompt": value["prompt"]}
    else:
        raise SerializationError("GroundTruthTurnInput: no variant present")
