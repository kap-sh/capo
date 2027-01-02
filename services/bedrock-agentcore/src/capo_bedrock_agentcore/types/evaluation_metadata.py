"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.session_metadata_list


class EvaluationMetadataSessionMetadataMember(TypedDict, closed=True):
    sessionMetadata: (
        "capo_bedrock_agentcore.types.session_metadata_list.SessionMetadataList"
    )


EvaluationMetadata: TypeAlias = (
    EvaluationMetadataSessionMetadataMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationMetadata) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationMetadata: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sessionMetadata" in value:
        import capo_bedrock_agentcore.types.session_metadata_list

        return {
            "sessionMetadata": capo_bedrock_agentcore.types.session_metadata_list._serialize_json(
                value["sessionMetadata"]
            )
        }
    else:
        raise SerializationError("EvaluationMetadata: no variant present")
