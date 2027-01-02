"""Generated from Smithy shape ``com.amazonaws.eks#OidcIdentityProviderConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.config_status
    import capo_eks.types.required_claims_map
    import capo_eks.types.string
    import capo_eks.types.tag_map


class OidcIdentityProviderConfig(TypedDict, closed=True):
    identity_provider_config_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of the configuration.</p>"""
    identity_provider_config_arn: NotRequired["capo_eks.types.string.String"]
    """<p>The ARN of the configuration.</p>"""
    cluster_name: NotRequired["capo_eks.types.string.String"]
    """<p>The name of your cluster.</p>"""
    issuer_url: NotRequired["capo_eks.types.string.String"]
    """<p>The URL of the OIDC identity provider that allows the API server to discover public signing keys for verifying tokens.</p>"""
    client_id: NotRequired["capo_eks.types.string.String"]
    """<p>This is also known as <i>audience</i>. The ID of the client application that makes authentication requests to the OIDC identity provider.</p>"""
    username_claim: NotRequired["capo_eks.types.string.String"]
    """<p>The JSON Web token (JWT) claim that is used as the username.</p>"""
    username_prefix: NotRequired["capo_eks.types.string.String"]
    """<p>The prefix that is prepended to username claims to prevent clashes with existing names. The prefix can't contain <code>system:</code> </p>"""
    groups_claim: NotRequired["capo_eks.types.string.String"]
    """<p>The JSON web token (JWT) claim that the provider uses to return your groups.</p>"""
    groups_prefix: NotRequired["capo_eks.types.string.String"]
    """<p>The prefix that is prepended to group claims to prevent clashes with existing names (such as <code>system:</code> groups). For example, the value<code> oidc:</code> creates group names like <code>oidc:engineering</code> and <code>oidc:infra</code>. The prefix can't contain <code>system:</code> </p>"""
    required_claims: NotRequired["capo_eks.types.required_claims_map.requiredClaimsMap"]
    """<p>The key-value pairs that describe required claims in the identity token. If set, each claim is verified to be present in the token with a matching value.</p>"""
    tags: NotRequired["capo_eks.types.tag_map.TagMap"]
    """<p>Metadata that assists with categorization and organization. Each tag consists of a key and an optional value. You define both. Tags don't propagate to any other cluster or Amazon Web Services resources.</p>"""
    status: NotRequired["capo_eks.types.config_status.configStatus"]
    """<p>The status of the OIDC identity provider.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OidcIdentityProviderConfig:
    out: OidcIdentityProviderConfig = {}  # type: ignore[typeddict-item]
    if data.get("identityProviderConfigName") is not None:
        out["identity_provider_config_name"] = data["identityProviderConfigName"]
    if data.get("identityProviderConfigArn") is not None:
        out["identity_provider_config_arn"] = data["identityProviderConfigArn"]
    if data.get("clusterName") is not None:
        out["cluster_name"] = data["clusterName"]
    if data.get("issuerUrl") is not None:
        out["issuer_url"] = data["issuerUrl"]
    if data.get("clientId") is not None:
        out["client_id"] = data["clientId"]
    if data.get("usernameClaim") is not None:
        out["username_claim"] = data["usernameClaim"]
    if data.get("usernamePrefix") is not None:
        out["username_prefix"] = data["usernamePrefix"]
    if data.get("groupsClaim") is not None:
        out["groups_claim"] = data["groupsClaim"]
    if data.get("groupsPrefix") is not None:
        out["groups_prefix"] = data["groupsPrefix"]
    if data.get("requiredClaims") is not None:
        import capo_eks.types.required_claims_map

        out["required_claims"] = capo_eks.types.required_claims_map._deserialize_json(
            data["requiredClaims"]
        )
    if data.get("tags") is not None:
        import capo_eks.types.tag_map

        out["tags"] = capo_eks.types.tag_map._deserialize_json(data["tags"])
    if data.get("status") is not None:
        import capo_eks.types.config_status

        out["status"] = capo_eks.types.config_status._deserialize_json(data["status"])
    return out
