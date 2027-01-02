"""Generated from Smithy shape ``com.amazonaws.ec2#FederatedAuthentication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class FederatedAuthentication(TypedDict, closed=True):
    saml_provider_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM SAML identity provider.</p>"""
    self_service_saml_provider_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM SAML identity provider for the self-service portal.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FederatedAuthentication:
    out: FederatedAuthentication = {}  # type: ignore[typeddict-item]
    child_saml_provider_arn = el.find("samlProviderArn")
    if child_saml_provider_arn is not None:
        out["saml_provider_arn"] = str(child_saml_provider_arn.text or "")
    child_self_service_saml_provider_arn = el.find("selfServiceSamlProviderArn")
    if child_self_service_saml_provider_arn is not None:
        out["self_service_saml_provider_arn"] = str(
            child_self_service_saml_provider_arn.text or ""
        )
    return out
