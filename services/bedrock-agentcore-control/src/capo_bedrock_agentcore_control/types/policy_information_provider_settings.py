"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_setting_name

PolicyInformationProviderSettings: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.policy_information_provider_setting_name.PolicyInformationProviderSettingName",
    "object",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PolicyInformationProviderSettings:
    out: PolicyInformationProviderSettings = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
