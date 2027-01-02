"""Generated from Smithy shape ``com.amazonaws.eks#DescribeIdentityProviderConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.identity_provider_config_response


class DescribeIdentityProviderConfigResponse(TypedDict, closed=True):
    identity_provider_config: NotRequired[
        "capo_eks.types.identity_provider_config_response.IdentityProviderConfigResponse"
    ]
    """<p>The object that represents an OpenID Connect (OIDC) identity provider configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeIdentityProviderConfigResponse:
    out: DescribeIdentityProviderConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("identityProviderConfig") is not None:
        import capo_eks.types.identity_provider_config_response

        out["identity_provider_config"] = (
            capo_eks.types.identity_provider_config_response._deserialize_json(
                data["identityProviderConfig"]
            )
        )
    return out
