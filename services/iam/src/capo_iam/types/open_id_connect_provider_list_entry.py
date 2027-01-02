"""Generated from Smithy shape ``com.amazonaws.iam#OpenIDConnectProviderListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.boolean_type


class OpenIDConnectProviderListEntry(TypedDict, closed=True):
    arn: NotRequired["capo_iam.types.arn_type.arnType"]
    is_trusted_identity_propagation_enabled: "capo_iam.types.boolean_type.booleanType"
    """<p>Specifies whether trusted identity propagation is enabled for the OpenID Connect (OIDC) provider. This is <code>true</code> when an IAM Identity Center instance is associated with the provider.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OpenIDConnectProviderListEntry:
    out: OpenIDConnectProviderListEntry = {}  # type: ignore[typeddict-item]
    child_arn = el.find("Arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    child_is_trusted_identity_propagation_enabled = el.find(
        "IsTrustedIdentityPropagationEnabled"
    )
    if child_is_trusted_identity_propagation_enabled is not None:
        out["is_trusted_identity_propagation_enabled"] = (
            child_is_trusted_identity_propagation_enabled.text or ""
        ).lower() == "true"
    else:
        out["is_trusted_identity_propagation_enabled"] = False
    return out
