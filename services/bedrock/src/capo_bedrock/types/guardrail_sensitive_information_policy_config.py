"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailSensitiveInformationPolicyConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_pii_entities_config
    import capo_bedrock.types.guardrail_regexes_config


class GuardrailSensitiveInformationPolicyConfig(TypedDict, closed=True):
    pii_entities_config: NotRequired[
        "capo_bedrock.types.guardrail_pii_entities_config.GuardrailPiiEntitiesConfig"
    ]
    """<p>A list of PII entities to configure to the guardrail.</p>"""
    regexes_config: NotRequired[
        "capo_bedrock.types.guardrail_regexes_config.GuardrailRegexesConfig"
    ]
    """<p>A list of regular expressions to configure to the guardrail.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailSensitiveInformationPolicyConfig) -> dict:
    out: dict = {}
    if "pii_entities_config" in value:
        import capo_bedrock.types.guardrail_pii_entities_config

        out["piiEntitiesConfig"] = (
            capo_bedrock.types.guardrail_pii_entities_config._serialize_json(
                value["pii_entities_config"]
            )
        )
    if "regexes_config" in value:
        import capo_bedrock.types.guardrail_regexes_config

        out["regexesConfig"] = (
            capo_bedrock.types.guardrail_regexes_config._serialize_json(
                value["regexes_config"]
            )
        )
    return out
