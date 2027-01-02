"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CreateUserPoolDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.domain_type
    import capo_cognito_identity_provider.types.routing_type
    import capo_cognito_identity_provider.types.wrapped_integer_type


class CreateUserPoolDomainResponse(TypedDict, closed=True):
    managed_login_version: NotRequired[
        "capo_cognito_identity_provider.types.wrapped_integer_type.WrappedIntegerType"
    ]
    """<p>The version of managed login branding applied your domain. A value of <code>1</code> indicates hosted UI (classic) and a version of <code>2</code> indicates managed login.</p>"""
    cloud_front_domain: NotRequired[
        "capo_cognito_identity_provider.types.domain_type.DomainType"
    ]
    """<p>The fully-qualified domain name (FQDN) of the Amazon CloudFront distribution that hosts your managed login or classic hosted UI pages. Your domain-name authority must have an alias record that points requests for your custom domain to this FQDN. Amazon Cognito returns this value if you set a custom domain with <code>CustomDomainConfig</code>. If you set an Amazon Cognito prefix domain, this parameter returns null.</p>"""
    routing: NotRequired[
        "capo_cognito_identity_provider.types.routing_type.RoutingType"
    ]
    """<p>The routing configuration that was applied to the user pool domain.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateUserPoolDomainResponse:
    out: CreateUserPoolDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedLoginVersion") is not None:
        out["managed_login_version"] = data["ManagedLoginVersion"]
    if data.get("CloudFrontDomain") is not None:
        out["cloud_front_domain"] = data["CloudFrontDomain"]
    if data.get("Routing") is not None:
        import capo_cognito_identity_provider.types.routing_type

        out["routing"] = (
            capo_cognito_identity_provider.types.routing_type._deserialize_aws_json_1_1(
                data["Routing"]
            )
        )
    return out
