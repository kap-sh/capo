"""Generated from Smithy shape ``com.amazonaws.eks#ListIdentityProviderConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.identity_provider_configs
    import capo_eks.types.string


class ListIdentityProviderConfigsResponse(TypedDict, closed=True):
    identity_provider_configs: NotRequired[
        "capo_eks.types.identity_provider_configs.IdentityProviderConfigs"
    ]
    """<p>The identity provider configurations for the cluster.</p>"""
    next_token: NotRequired["capo_eks.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListIdentityProviderConfigsResponse</code> request. When the results of a <code>ListIdentityProviderConfigsResponse</code> request exceed <code>maxResults</code>, you can use this value to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p> <note> <p>This token should be treated as an opaque identifier that is used only to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIdentityProviderConfigsResponse:
    out: ListIdentityProviderConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("identityProviderConfigs") is not None:
        import capo_eks.types.identity_provider_configs

        out["identity_provider_configs"] = (
            capo_eks.types.identity_provider_configs._deserialize_json(
                data["identityProviderConfigs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
