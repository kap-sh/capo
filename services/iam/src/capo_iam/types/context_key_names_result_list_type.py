"""Generated from Smithy shape ``com.amazonaws.iam#ContextKeyNamesResultListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.context_key_name_type

ContextKeyNamesResultListType: TypeAlias = list[
    "capo_iam.types.context_key_name_type.ContextKeyNameType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ContextKeyNamesResultListType:
    out: ContextKeyNamesResultListType = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ContextKeyNamesResultListType:
    out: ContextKeyNamesResultListType = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
