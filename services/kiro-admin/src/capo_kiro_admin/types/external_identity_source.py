"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ExternalIdentitySource``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.client_id
    import capo_kiro_admin.types.issuer_url
    import capo_kiro_admin.types.oidc_claim_keys
    import capo_kiro_admin.types.role_arn
    import capo_kiro_admin.types.subscription_start_type


class ExternalIdentitySource(TypedDict, closed=True):
    issuer_url: "capo_kiro_admin.types.issuer_url.IssuerUrl"
    """The issuer URL of the identity provider. For Microsoft Entra ID and Okta, Kiro reads the user claims without extra configuration. For other providers, specify `oidcClaimKeys` and set `subscriptionStartType` to `JUST_IN_TIME`."""
    client_id: "capo_kiro_admin.types.client_id.ClientId"
    """The client ID of the application you registered for Kiro in the identity provider."""
    subscription_start_type: NotRequired[
        "capo_kiro_admin.types.subscription_start_type.SubscriptionStartType"
    ]
    """How users get a Kiro subscription. The default is `ADMIN`. - `ADMIN` - You subscribe users and groups with CreateAssignment. - `JUST_IN_TIME` - Users are subscribed the first time they sign in. Requires `jitSubscriptionRoleArn`."""
    jit_subscription_role_arn: NotRequired["capo_kiro_admin.types.role_arn.RoleArn"]
    """The Amazon Resource Name (ARN) of the IAM role that Kiro assumes to subscribe users when they first sign in. Required when `subscriptionStartType` is `JUST_IN_TIME`, and not allowed otherwise. You need `iam:PassRole` permission for this role."""
    oidc_claim_keys: NotRequired["capo_kiro_admin.types.oidc_claim_keys.OIDCClaimKeys"]
    """The names of the token claims Kiro reads to identify users. Required for identity providers other than Microsoft Entra ID and Okta."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExternalIdentitySource) -> dict:
    out: dict = {}
    out["issuerUrl"] = value["issuer_url"]
    out["clientId"] = value["client_id"]
    if "subscription_start_type" in value:
        import capo_kiro_admin.types.subscription_start_type

        out["subscriptionStartType"] = (
            capo_kiro_admin.types.subscription_start_type._serialize_aws_json_1_0(
                value["subscription_start_type"]
            )
        )
    if "jit_subscription_role_arn" in value:
        out["jitSubscriptionRoleArn"] = value["jit_subscription_role_arn"]
    if "oidc_claim_keys" in value:
        import capo_kiro_admin.types.oidc_claim_keys

        out["oidcClaimKeys"] = (
            capo_kiro_admin.types.oidc_claim_keys._serialize_aws_json_1_0(
                value["oidc_claim_keys"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExternalIdentitySource) -> dict:
    out: dict = {}
    out["issuerUrl"] = value["issuer_url"]
    out["clientId"] = value["client_id"]
    if "subscription_start_type" in value:
        import capo_kiro_admin.types.subscription_start_type

        out["subscriptionStartType"] = (
            capo_kiro_admin.types.subscription_start_type._serialize_cbor(
                value["subscription_start_type"]
            )
        )
    if "jit_subscription_role_arn" in value:
        out["jitSubscriptionRoleArn"] = value["jit_subscription_role_arn"]
    if "oidc_claim_keys" in value:
        import capo_kiro_admin.types.oidc_claim_keys

        out["oidcClaimKeys"] = capo_kiro_admin.types.oidc_claim_keys._serialize_cbor(
            value["oidc_claim_keys"]
        )
    return out


def _redact_sensitive(value: ExternalIdentitySource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "issuer_url" in value:
        out["issuer_url"] = "*** Sensitive Data Redacted ***"
    if "client_id" in value:
        out["client_id"] = "*** Sensitive Data Redacted ***"
    if "oidc_claim_keys" in value:
        import capo_kiro_admin.types.oidc_claim_keys

        out["oidc_claim_keys"] = (
            capo_kiro_admin.types.oidc_claim_keys._redact_sensitive(
                value["oidc_claim_keys"]
            )
        )
    return out
