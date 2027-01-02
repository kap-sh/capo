"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2ClientVpnEndpointAuthenticationOptionsFederatedAuthenticationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEc2ClientVpnEndpointAuthenticationOptionsFederatedAuthenticationDetails(
    TypedDict, closed=True
):
    saml_provider_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The Amazon Resource Name (ARN) of the IAM SAML identity provider. </p>"""
    self_service_saml_provider_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The Amazon Resource Name (ARN) of the IAM SAML identity provider for the self-service portal. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2ClientVpnEndpointAuthenticationOptionsFederatedAuthenticationDetails,
) -> dict:
    out: dict = {}
    if "saml_provider_arn" in value:
        out["SamlProviderArn"] = value["saml_provider_arn"]
    if "self_service_saml_provider_arn" in value:
        out["SelfServiceSamlProviderArn"] = value["self_service_saml_provider_arn"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2ClientVpnEndpointAuthenticationOptionsFederatedAuthenticationDetails:
    out: AwsEc2ClientVpnEndpointAuthenticationOptionsFederatedAuthenticationDetails = {}  # type: ignore[typeddict-item]
    if data.get("SamlProviderArn") is not None:
        out["saml_provider_arn"] = data["SamlProviderArn"]
    if data.get("SelfServiceSamlProviderArn") is not None:
        out["self_service_saml_provider_arn"] = data["SelfServiceSamlProviderArn"]
    return out
