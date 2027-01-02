"""Generated from Smithy shape ``com.amazonaws.iam#ListOpenIDConnectProvidersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.open_id_connect_provider_list_type


class ListOpenIDConnectProvidersResponse(TypedDict, closed=True):
    open_id_connect_provider_list: NotRequired[
        "capo_iam.types.open_id_connect_provider_list_type.OpenIDConnectProviderListType"
    ]
    """<p>The list of IAM OIDC provider resource objects defined in the Amazon Web Services account.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListOpenIDConnectProvidersResponse:
    out: ListOpenIDConnectProvidersResponse = {}  # type: ignore[typeddict-item]
    child_open_id_connect_provider_list = el.find("OpenIDConnectProviderList")
    if child_open_id_connect_provider_list is not None:
        import capo_iam.types.open_id_connect_provider_list_type

        out["open_id_connect_provider_list"] = (
            capo_iam.types.open_id_connect_provider_list_type._deserialize_query(
                child_open_id_connect_provider_list
            )
        )
    return out
