"""Generated from Smithy shape ``com.amazonaws.eks#DisassociateIdentityProviderConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.identity_provider_config
    import capo_eks.types.string


class DisassociateIdentityProviderConfigRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of your cluster.</p>"""
    identity_provider_config: (
        "capo_eks.types.identity_provider_config.IdentityProviderConfig"
    )
    """<p>An object representing an identity provider configuration.</p>"""
    client_request_token: NotRequired["capo_eks.types.string.String"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateIdentityProviderConfigRequest) -> dict:
    out: dict = {}
    import capo_eks.types.identity_provider_config

    out["identityProviderConfig"] = (
        capo_eks.types.identity_provider_config._serialize_json(
            value["identity_provider_config"]
        )
    )
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    return out
