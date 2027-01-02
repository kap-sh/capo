"""Generated from Smithy shape ``com.amazonaws.iam#accountAliasListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.account_alias_type

accountAliasListType: TypeAlias = list[
    "capo_iam.types.account_alias_type.accountAliasType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> accountAliasListType:
    out: accountAliasListType = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> accountAliasListType:
    out: accountAliasListType = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
