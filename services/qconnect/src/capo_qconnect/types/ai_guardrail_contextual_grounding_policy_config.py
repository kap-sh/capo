"""Generated from Smithy shape ``com.amazonaws.qconnect#AIGuardrailContextualGroundingPolicyConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.guardrail_contextual_grounding_filters_config


class AIGuardrailContextualGroundingPolicyConfig(TypedDict, closed=True):
    filters_config: "capo_qconnect.types.guardrail_contextual_grounding_filters_config.GuardrailContextualGroundingFiltersConfig"
    """<p>The filter configuration details for the AI Guardrails contextual grounding policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AIGuardrailContextualGroundingPolicyConfig) -> dict:
    out: dict = {}
    import capo_qconnect.types.guardrail_contextual_grounding_filters_config

    out["filtersConfig"] = (
        capo_qconnect.types.guardrail_contextual_grounding_filters_config._serialize_json(
            value["filters_config"]
        )
    )
    return out


def _deserialize_json(data: dict) -> AIGuardrailContextualGroundingPolicyConfig:
    out: AIGuardrailContextualGroundingPolicyConfig = {}  # type: ignore[typeddict-item]
    if data.get("filtersConfig") is not None:
        import capo_qconnect.types.guardrail_contextual_grounding_filters_config

        out["filters_config"] = (
            capo_qconnect.types.guardrail_contextual_grounding_filters_config._deserialize_json(
                data["filtersConfig"]
            )
        )
    else:
        out["filters_config"] = []
    return out


def _redact_sensitive(
    value: AIGuardrailContextualGroundingPolicyConfig,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "filters_config" in value:
        import capo_qconnect.types.guardrail_contextual_grounding_filters_config

        out["filters_config"] = (
            capo_qconnect.types.guardrail_contextual_grounding_filters_config._redact_sensitive(
                value["filters_config"]
            )
        )
    return out
