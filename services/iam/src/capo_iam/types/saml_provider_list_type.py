"""Generated from Smithy shape ``com.amazonaws.iam#SAMLProviderListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.saml_provider_list_entry

SAMLProviderListType: TypeAlias = list[
    "capo_iam.types.saml_provider_list_entry.SAMLProviderListEntry"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SAMLProviderListType:
    import capo_iam.types.saml_provider_list_entry

    out: SAMLProviderListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.saml_provider_list_entry._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SAMLProviderListType:
    import capo_iam.types.saml_provider_list_entry

    out: SAMLProviderListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.saml_provider_list_entry._deserialize_query(child))
    return out
