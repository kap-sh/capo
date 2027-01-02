"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.span_ids
    import capo_bedrock_agentcore.types.trace_ids


class EvaluationTargetSpanIdsMember(TypedDict, closed=True):
    spanIds: "capo_bedrock_agentcore.types.span_ids.SpanIds"


class EvaluationTargetTraceIdsMember(TypedDict, closed=True):
    traceIds: "capo_bedrock_agentcore.types.trace_ids.TraceIds"


EvaluationTarget: TypeAlias = (
    EvaluationTargetSpanIdsMember | EvaluationTargetTraceIdsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationTarget) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationTarget: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "spanIds" in value:
        import capo_bedrock_agentcore.types.span_ids

        return {
            "spanIds": capo_bedrock_agentcore.types.span_ids._serialize_json(
                value["spanIds"]
            )
        }
    elif "traceIds" in value:
        import capo_bedrock_agentcore.types.trace_ids

        return {
            "traceIds": capo_bedrock_agentcore.types.trace_ids._serialize_json(
                value["traceIds"]
            )
        }
    else:
        raise SerializationError("EvaluationTarget: no variant present")
