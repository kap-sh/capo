"""Generated from Smithy shape ``com.amazonaws.eks#IdentityProviderConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.oidc_identity_provider_config


class IdentityProviderConfigResponse(TypedDict, closed=True):
    oidc: NotRequired[
        "capo_eks.types.oidc_identity_provider_config.OidcIdentityProviderConfig"
    ]
    """<p>An object representing an OpenID Connect (OIDC) identity provider configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdentityProviderConfigResponse:
    out: IdentityProviderConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("oidc") is not None:
        import capo_eks.types.oidc_identity_provider_config

        out["oidc"] = capo_eks.types.oidc_identity_provider_config._deserialize_json(
            data["oidc"]
        )
    return out
