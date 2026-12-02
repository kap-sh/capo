"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_setting_name

PolicyInformationProviderSettings: TypeAlias = dict[
    "capo_bedrock_agentcore_control.types.policy_information_provider_setting_name.PolicyInformationProviderSettingName",
    "object",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: PolicyInformationProviderSettings) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def deserialize_json(data: dict) -> PolicyInformationProviderSettings:
    out: PolicyInformationProviderSettings = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
