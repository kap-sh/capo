"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailSensitiveInformationPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_pii_entities
    import capo_bedrock.types.guardrail_regexes


class GuardrailSensitiveInformationPolicy(TypedDict, closed=True):
    pii_entities: NotRequired[
        "capo_bedrock.types.guardrail_pii_entities.GuardrailPiiEntities"
    ]
    """<p>The list of PII entities configured for the guardrail.</p>"""
    regexes: NotRequired["capo_bedrock.types.guardrail_regexes.GuardrailRegexes"]
    """<p>The list of regular expressions configured for the guardrail.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailSensitiveInformationPolicy:
    out: GuardrailSensitiveInformationPolicy = {}  # type: ignore[typeddict-item]
    if data.get("piiEntities") is not None:
        import capo_bedrock.types.guardrail_pii_entities

        out["pii_entities"] = (
            capo_bedrock.types.guardrail_pii_entities._deserialize_json(
                data["piiEntities"]
            )
        )
    if data.get("regexes") is not None:
        import capo_bedrock.types.guardrail_regexes

        out["regexes"] = capo_bedrock.types.guardrail_regexes._deserialize_json(
            data["regexes"]
        )
    return out
