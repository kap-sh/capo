"""Generated from Smithy shape ``com.amazonaws.redshift#AttributeValueList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.attribute_value_target

AttributeValueList: TypeAlias = list[
    "capo_redshift.types.attribute_value_target.AttributeValueTarget"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AttributeValueList:
    import capo_redshift.types.attribute_value_target

    out: AttributeValueList = []
    for child in el.findall("AttributeValueTarget"):
        out.append(capo_redshift.types.attribute_value_target._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AttributeValueList:
    import capo_redshift.types.attribute_value_target

    out: AttributeValueList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.attribute_value_target._deserialize_query(child))
    return out
