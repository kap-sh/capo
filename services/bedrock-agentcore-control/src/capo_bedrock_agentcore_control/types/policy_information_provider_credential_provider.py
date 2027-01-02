"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderCredentialProvider``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_api_key_credential_provider
    import capo_bedrock_agentcore_control.types.policy_information_provider_iam_credentials


class PolicyInformationProviderCredentialProviderApiKeyMember(TypedDict, closed=True):
    apiKey: "capo_bedrock_agentcore_control.types.policy_information_provider_api_key_credential_provider.PolicyInformationProviderApiKeyCredentialProvider"


class PolicyInformationProviderCredentialProviderIamMember(TypedDict, closed=True):
    iam: "capo_bedrock_agentcore_control.types.policy_information_provider_iam_credentials.PolicyInformationProviderIamCredentials"


PolicyInformationProviderCredentialProvider: TypeAlias = (
    PolicyInformationProviderCredentialProviderApiKeyMember
    | PolicyInformationProviderCredentialProviderIamMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyInformationProviderCredentialProvider) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PolicyInformationProviderCredentialProvider: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "apiKey" in value:
        import capo_bedrock_agentcore_control.types.policy_information_provider_api_key_credential_provider

        return {
            "apiKey": capo_bedrock_agentcore_control.types.policy_information_provider_api_key_credential_provider._serialize_json(
                value["apiKey"]
            )
        }
    elif "iam" in value:
        import capo_bedrock_agentcore_control.types.policy_information_provider_iam_credentials

        return {
            "iam": capo_bedrock_agentcore_control.types.policy_information_provider_iam_credentials._serialize_json(
                value["iam"]
            )
        }
    else:
        raise SerializationError(
            "PolicyInformationProviderCredentialProvider: no variant present"
        )


def _deserialize_json(data: dict) -> PolicyInformationProviderCredentialProvider:
    if data.get("apiKey") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_api_key_credential_provider

        return {
            "apiKey": capo_bedrock_agentcore_control.types.policy_information_provider_api_key_credential_provider._deserialize_json(
                data["apiKey"]
            )
        }
    elif data.get("iam") is not None:
        import capo_bedrock_agentcore_control.types.policy_information_provider_iam_credentials

        return {
            "iam": capo_bedrock_agentcore_control.types.policy_information_provider_iam_credentials._deserialize_json(
                data["iam"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "PolicyInformationProviderCredentialProvider: no recognized variant key"
        )
