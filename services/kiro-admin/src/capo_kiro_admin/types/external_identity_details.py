"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ExternalIdentityDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.client_id
    import capo_kiro_admin.types.issuer_url
    import capo_kiro_admin.types.role_arn
    import capo_kiro_admin.types.subscription_start_type


class ExternalIdentityDetails(TypedDict, closed=True):
    issuer_url: NotRequired["capo_kiro_admin.types.issuer_url.IssuerUrl"]
    """The issuer URL of the external identity provider."""
    client_id: NotRequired["capo_kiro_admin.types.client_id.ClientId"]
    """The client ID of the application registered for Kiro in the identity provider."""
    scim_endpoint: NotRequired["str"]
    """The SCIM endpoint your identity provider uses to provision users and groups to Kiro."""
    subscription_start_type: NotRequired[
        "capo_kiro_admin.types.subscription_start_type.SubscriptionStartType"
    ]
    """How users get a Kiro subscription. If this value is absent, the profile behaves as `ADMIN`."""
    jit_subscription_role_arn: NotRequired["capo_kiro_admin.types.role_arn.RoleArn"]
    """The Amazon Resource Name (ARN) of the IAM role that Kiro assumes to subscribe users when they first sign in."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ExternalIdentityDetails:
    out: ExternalIdentityDetails = {}  # type: ignore[typeddict-item]
    if data.get("issuerUrl") is not None:
        out["issuer_url"] = data["issuerUrl"]
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    if data.get("scimEndpoint") is not None:
        out["scim_endpoint"] = data["scimEndpoint"]
    if data.get("subscriptionStartType") is not None:
        import capo_kiro_admin.types.subscription_start_type

        out["subscription_start_type"] = (
            capo_kiro_admin.types.subscription_start_type._deserialize_aws_json_1_0(
                data["subscriptionStartType"]
            )
        )
    if data.get("jitSubscriptionRoleArn") is not None:
        out["jit_subscription_role_arn"] = data["jitSubscriptionRoleArn"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ExternalIdentityDetails:
    out: ExternalIdentityDetails = {}  # type: ignore[typeddict-item]
    if data.get("issuerUrl") is not None:
        out["issuer_url"] = data["issuerUrl"]
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    if data.get("scimEndpoint") is not None:
        out["scim_endpoint"] = data["scimEndpoint"]
    if data.get("subscriptionStartType") is not None:
        import capo_kiro_admin.types.subscription_start_type

        out["subscription_start_type"] = (
            capo_kiro_admin.types.subscription_start_type._deserialize_cbor(
                data["subscriptionStartType"]
            )
        )
    if data.get("jitSubscriptionRoleArn") is not None:
        out["jit_subscription_role_arn"] = data["jitSubscriptionRoleArn"]
    return out


def _redact_sensitive(value: ExternalIdentityDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "issuer_url" in value:
        out["issuer_url"] = "*** Sensitive Data Redacted ***"
    if "client_id" in value:
        out["client_id"] = "*** Sensitive Data Redacted ***"
    return out
