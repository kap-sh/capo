"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedPolicyInformationProviderUrl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.policy_information_provider_url


class UpdatedPolicyInformationProviderUrl(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.policy_information_provider_url.PolicyInformationProviderUrl"
    ]
    """<p>The URL of your provider endpoint. For a provider with a default URL (<code>CheckPoint</code>, <code>PromptSecurity</code>, or <code>Zscaler</code>), omit this field to return to the default URL. The URL must use HTTPS and must not include a port, and its host name must match the provider:</p> <dl> <dt>CheckPoint</dt> <dd> <p> <code>api.lakera.ai</code> </p> </dd> <dt>Netskope</dt> <dd> <p>A subdomain of <code>goskope.com</code> </p> </dd> <dt>PromptSecurity</dt> <dd> <p>A subdomain of <code>prompt.security</code> </p> </dd> <dt>Rubrik</dt> <dd> <p>A Rubrik Agent Cloud webhook host name, such as <code>webhooks.air-prod.predibase.com</code> </p> </dd> <dt>Zscaler</dt> <dd> <p> <code>api.zseclipse.net</code> or a regional host name such as <code>api.us1.zseclipse.net</code> </p> </dd> </dl>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdatedPolicyInformationProviderUrl) -> dict:
    out: dict = {}
    if "optional_value" in value:
        out["optionalValue"] = value["optional_value"]
    return out


def deserialize_json(data: dict) -> UpdatedPolicyInformationProviderUrl:
    out: UpdatedPolicyInformationProviderUrl = {}  # type: ignore[typeddict-item]
    if data.get("optionalValue") is not None:
        out["optional_value"] = data["optionalValue"]
    return out
