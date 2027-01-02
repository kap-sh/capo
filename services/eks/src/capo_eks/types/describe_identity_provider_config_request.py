"""Generated from Smithy shape ``com.amazonaws.eks#DescribeIdentityProviderConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_eks.types.identity_provider_config
    import capo_eks.types.string


class DescribeIdentityProviderConfigRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of your cluster.</p>"""
    identity_provider_config: (
        "capo_eks.types.identity_provider_config.IdentityProviderConfig"
    )
    """<p>An object representing an identity provider configuration.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeIdentityProviderConfigRequest) -> dict:
    out: dict = {}
    import capo_eks.types.identity_provider_config

    out["identityProviderConfig"] = (
        capo_eks.types.identity_provider_config._serialize_json(
            value["identity_provider_config"]
        )
    )
    return out
