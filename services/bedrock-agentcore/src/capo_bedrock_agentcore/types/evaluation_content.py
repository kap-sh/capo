"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationContent``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember


class EvaluationContentTextMember(TypedDict, closed=True):
    text: "str"


EvaluationContent: TypeAlias = EvaluationContentTextMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationContent) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationContent: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        return {"text": value["text"]}
    else:
        raise SerializationError("EvaluationContent: no variant present")
