"""Generated from Smithy shape ``com.amazonaws.ec2#FederatedAuthenticationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class FederatedAuthenticationRequest(TypedDict, closed=True):
    saml_provider_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM SAML identity provider.</p>"""
    self_service_saml_provider_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the IAM SAML identity provider for the self-service portal.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FederatedAuthenticationRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "saml_provider_arn" in value:
        pairs.append((f"{key_prefix}SAMLProviderArn", str(value["saml_provider_arn"])))
    if "self_service_saml_provider_arn" in value:
        pairs.append(
            (
                f"{key_prefix}SelfServiceSAMLProviderArn",
                str(value["self_service_saml_provider_arn"]),
            )
        )
