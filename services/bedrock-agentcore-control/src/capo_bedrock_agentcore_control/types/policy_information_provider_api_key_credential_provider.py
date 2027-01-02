"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PolicyInformationProviderApiKeyCredentialProvider``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.api_key_credential_provider_arn


class PolicyInformationProviderApiKeyCredentialProvider(TypedDict, closed=True):
    arn: "capo_bedrock_agentcore_control.types.api_key_credential_provider_arn.ApiKeyCredentialProviderArn"
    """<p>The Amazon Resource Name (ARN) of the API key credential provider in AgentCore Identity that stores your provider API key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyInformationProviderApiKeyCredentialProvider) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


def _deserialize_json(data: dict) -> PolicyInformationProviderApiKeyCredentialProvider:
    out: PolicyInformationProviderApiKeyCredentialProvider = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
