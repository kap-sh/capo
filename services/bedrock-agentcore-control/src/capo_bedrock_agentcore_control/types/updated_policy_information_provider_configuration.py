"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedPolicyInformationProviderConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.update_policy_information_provider_configuration


class UpdatedPolicyInformationProviderConfiguration(TypedDict, closed=True):
    provider_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.update_policy_information_provider_configuration.UpdatePolicyInformationProviderConfiguration"
    ]
    """<p>The configuration fields to set for the provider. Omit this field to remove the provider from the policy engine.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatedPolicyInformationProviderConfiguration) -> dict:
    out: dict = {}
    if "provider_configuration" in value:
        import capo_bedrock_agentcore_control.types.update_policy_information_provider_configuration

        out["providerConfiguration"] = (
            capo_bedrock_agentcore_control.types.update_policy_information_provider_configuration.serialize_json(
                value["provider_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdatedPolicyInformationProviderConfiguration:
    out: UpdatedPolicyInformationProviderConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("providerConfiguration") is not None:
        import capo_bedrock_agentcore_control.types.update_policy_information_provider_configuration

        out["provider_configuration"] = (
            capo_bedrock_agentcore_control.types.update_policy_information_provider_configuration.deserialize_json(
                data["providerConfiguration"]
            )
        )
    return out
