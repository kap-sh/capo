"""Generated from Smithy shape ``com.amazonaws.iam#OpenIDConnectProviderListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.open_id_connect_provider_list_entry

OpenIDConnectProviderListType: TypeAlias = list[
    "capo_iam.types.open_id_connect_provider_list_entry.OpenIDConnectProviderListEntry"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OpenIDConnectProviderListType:
    import capo_iam.types.open_id_connect_provider_list_entry

    out: OpenIDConnectProviderListType = []
    for child in el.findall("member"):
        out.append(
            capo_iam.types.open_id_connect_provider_list_entry._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> OpenIDConnectProviderListType:
    import capo_iam.types.open_id_connect_provider_list_entry

    out: OpenIDConnectProviderListType = []
    for child in parent.findall(tag):
        out.append(
            capo_iam.types.open_id_connect_provider_list_entry._deserialize_query(child)
        )
    return out
