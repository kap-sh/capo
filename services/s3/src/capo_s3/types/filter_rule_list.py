"""Generated from Smithy shape ``com.amazonaws.s3#FilterRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.filter_rule

FilterRuleList: TypeAlias = list["capo_s3.types.filter_rule.FilterRule"]


# --- restXml ser/de ---
def _serialize_xml(value: FilterRuleList, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    for item in value:
        import capo_s3.types.filter_rule

        capo_s3.types.filter_rule._serialize_xml(item, el, "member")


def _deserialize_xml(el: Element) -> FilterRuleList:
    import capo_s3.types.filter_rule

    out: FilterRuleList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.filter_rule._deserialize_xml(child))
    return out


def _serialize_xml_flat(value: FilterRuleList, parent: Element, tag: str) -> None:
    """Variant for parents with ``@xmlFlattened`` on the referencing member. Items go directly under ``parent``."""
    for item in value:
        import capo_s3.types.filter_rule

        capo_s3.types.filter_rule._serialize_xml(item, parent, tag)


def _deserialize_xml_flat(parent: Element, tag: str) -> FilterRuleList:
    import capo_s3.types.filter_rule

    out: FilterRuleList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.filter_rule._deserialize_xml(child))
    return out
