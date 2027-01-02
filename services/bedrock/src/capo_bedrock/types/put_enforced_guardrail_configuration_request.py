"""Generated from Smithy shape ``com.amazonaws.bedrock#PutEnforcedGuardrailConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.account_enforced_guardrail_configuration_id
    import capo_bedrock.types.account_enforced_guardrail_inference_input_configuration


class PutEnforcedGuardrailConfigurationRequest(TypedDict, closed=True):
    config_id: NotRequired[
        "capo_bedrock.types.account_enforced_guardrail_configuration_id.AccountEnforcedGuardrailConfigurationId"
    ]
    """<p>Unique ID for the account enforced configuration.</p>"""
    guardrail_inference_config: "capo_bedrock.types.account_enforced_guardrail_inference_input_configuration.AccountEnforcedGuardrailInferenceInputConfiguration"
    """<p>Account-level enforced guardrail input configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutEnforcedGuardrailConfigurationRequest) -> dict:
    out: dict = {}
    if "config_id" in value:
        out["configId"] = value["config_id"]
    import capo_bedrock.types.account_enforced_guardrail_inference_input_configuration

    out["guardrailInferenceConfig"] = (
        capo_bedrock.types.account_enforced_guardrail_inference_input_configuration._serialize_json(
            value["guardrail_inference_config"]
        )
    )
    return out
