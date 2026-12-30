"""Generated from Smithy shape ``com.amazonaws.cloudfront#FunctionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.function_summary

FunctionSummaryList: TypeAlias = list[
    "capo_cloudfront.types.function_summary.FunctionSummary"
]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> FunctionSummaryList:
    import capo_cloudfront.types.function_summary

    out: FunctionSummaryList = []
    for child in el.findall("FunctionSummary"):
        out.append(capo_cloudfront.types.function_summary.deserialize_xml(child))
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> FunctionSummaryList:
    import capo_cloudfront.types.function_summary

    out: FunctionSummaryList = []
    for child in parent.findall(tag):
        out.append(capo_cloudfront.types.function_summary.deserialize_xml(child))
    return out
