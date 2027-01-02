"""Generated from Smithy shape ``com.amazonaws.iam#inlinePolicyTemplateListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.inline_policy

inlinePolicyTemplateListType: TypeAlias = list[
    "capo_iam.types.inline_policy.InlinePolicy"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> inlinePolicyTemplateListType:
    import capo_iam.types.inline_policy

    out: inlinePolicyTemplateListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.inline_policy._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> inlinePolicyTemplateListType:
    import capo_iam.types.inline_policy

    out: inlinePolicyTemplateListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.inline_policy._deserialize_query(child))
    return out
