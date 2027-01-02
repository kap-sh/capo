"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailSensitiveInformationPolicyAssessment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter_list
    import capo_bedrock_agent_runtime.types.guardrail_regex_filter_list


class GuardrailSensitiveInformationPolicyAssessment(TypedDict, closed=True):
    pii_entities: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter_list.GuardrailPiiEntityFilterList"
    ]
    """<p>The details of the PII entities used in the sensitive policy assessment for the Guardrail.</p>"""
    regexes: NotRequired[
        "capo_bedrock_agent_runtime.types.guardrail_regex_filter_list.GuardrailRegexFilterList"
    ]
    """<p>The details of the regexes used in the sensitive policy assessment for the Guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailSensitiveInformationPolicyAssessment:
    out: GuardrailSensitiveInformationPolicyAssessment = {}  # type: ignore[typeddict-item]
    if data.get("piiEntities") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter_list

        out["pii_entities"] = (
            capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter_list._deserialize_json(
                data["piiEntities"]
            )
        )
    if data.get("regexes") is not None:
        import capo_bedrock_agent_runtime.types.guardrail_regex_filter_list

        out["regexes"] = (
            capo_bedrock_agent_runtime.types.guardrail_regex_filter_list._deserialize_json(
                data["regexes"]
            )
        )
    return out
