"""Generated from Smithy shape ``com.amazonaws.cloudfront#ConnectionFunctionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_function_summary

ConnectionFunctionSummaryList: TypeAlias = list[
    "capo_cloudfront.types.connection_function_summary.ConnectionFunctionSummary"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ConnectionFunctionSummaryList:
    import capo_cloudfront.types.connection_function_summary

    out: ConnectionFunctionSummaryList = []
    for child in el.findall("ConnectionFunctionSummary"):
        out.append(
            capo_cloudfront.types.connection_function_summary._deserialize_xml(child)
        )
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ConnectionFunctionSummaryList:
    import capo_cloudfront.types.connection_function_summary

    out: ConnectionFunctionSummaryList = []
    for child in parent.findall(tag):
        out.append(
            capo_cloudfront.types.connection_function_summary._deserialize_xml(child)
        )
    return out
