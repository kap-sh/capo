"""Generated from Smithy shape ``com.amazonaws.iam#ListSAMLProvidersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.saml_provider_list_type


class ListSAMLProvidersResponse(TypedDict, closed=True):
    saml_provider_list: NotRequired[
        "capo_iam.types.saml_provider_list_type.SAMLProviderListType"
    ]
    """<p>The list of SAML provider resource objects defined in IAM for this Amazon Web Services account.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListSAMLProvidersResponse:
    out: ListSAMLProvidersResponse = {}  # type: ignore[typeddict-item]
    child_saml_provider_list = el.find("SAMLProviderList")
    if child_saml_provider_list is not None:
        import capo_iam.types.saml_provider_list_type

        out["saml_provider_list"] = (
            capo_iam.types.saml_provider_list_type._deserialize_query(
                child_saml_provider_list
            )
        )
    return out
