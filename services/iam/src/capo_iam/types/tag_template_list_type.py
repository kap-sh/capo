"""Generated from Smithy shape ``com.amazonaws.iam#tagTemplateListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.tag_template

tagTemplateListType: TypeAlias = list["capo_iam.types.tag_template.TagTemplate"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> tagTemplateListType:
    import capo_iam.types.tag_template

    out: tagTemplateListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.tag_template._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> tagTemplateListType:
    import capo_iam.types.tag_template

    out: tagTemplateListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.tag_template._deserialize_query(child))
    return out
