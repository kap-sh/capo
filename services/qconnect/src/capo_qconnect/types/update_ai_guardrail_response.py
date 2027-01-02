"""Generated from Smithy shape ``com.amazonaws.qconnect#UpdateAIGuardrailResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_guardrail_data


class UpdateAIGuardrailResponse(TypedDict, closed=True):
    ai_guardrail: NotRequired["capo_qconnect.types.ai_guardrail_data.AIGuardrailData"]
    """<p>The data of the updated Amazon Q in Connect AI Guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAIGuardrailResponse:
    out: UpdateAIGuardrailResponse = {}  # type: ignore[typeddict-item]
    if data.get("aiGuardrail") is not None:
        import capo_qconnect.types.ai_guardrail_data

        out["ai_guardrail"] = capo_qconnect.types.ai_guardrail_data._deserialize_json(
            data["aiGuardrail"]
        )
    return out


def _redact_sensitive(value: UpdateAIGuardrailResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ai_guardrail" in value:
        import capo_qconnect.types.ai_guardrail_data

        out["ai_guardrail"] = capo_qconnect.types.ai_guardrail_data._redact_sensitive(
            value["ai_guardrail"]
        )
    return out
