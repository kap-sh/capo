"""Generated from Smithy shape ``com.amazonaws.cloudfront#ConnectionGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_group_summary

ConnectionGroupSummaryList: TypeAlias = list[
    "capo_cloudfront.types.connection_group_summary.ConnectionGroupSummary"
]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> ConnectionGroupSummaryList:
    import capo_cloudfront.types.connection_group_summary

    out: ConnectionGroupSummaryList = []
    for child in el.findall("ConnectionGroupSummary"):
        out.append(
            capo_cloudfront.types.connection_group_summary.deserialize_xml(child)
        )
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> ConnectionGroupSummaryList:
    import capo_cloudfront.types.connection_group_summary

    out: ConnectionGroupSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.connection_group_summary.deserialize_xml(child)
        )
    return out
