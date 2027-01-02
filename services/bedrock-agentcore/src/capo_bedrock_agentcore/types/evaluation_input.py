"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#EvaluationInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.spans


class EvaluationInputSessionSpansMember(TypedDict, closed=True):
    sessionSpans: "capo_bedrock_agentcore.types.spans.Spans"


EvaluationInput: TypeAlias = EvaluationInputSessionSpansMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EvaluationInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "sessionSpans" in value:
        import capo_bedrock_agentcore.types.spans

        return {
            "sessionSpans": capo_bedrock_agentcore.types.spans._serialize_json(
                value["sessionSpans"]
            )
        }
    else:
        raise SerializationError("EvaluationInput: no variant present")


def _redact_sensitive(value: EvaluationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sessionSpans" in value:
        out["sessionSpans"] = "*** Sensitive Data Redacted ***"
    return out
