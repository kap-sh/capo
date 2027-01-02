"""Generated from Smithy shape ``com.amazonaws.ec2#AnalysisComponentList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.analysis_component

AnalysisComponentList: TypeAlias = list[
    "capo_ec2.types.analysis_component.AnalysisComponent"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AnalysisComponentList:
    import capo_ec2.types.analysis_component

    out: AnalysisComponentList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.analysis_component._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> AnalysisComponentList:
    import capo_ec2.types.analysis_component

    out: AnalysisComponentList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.analysis_component._deserialize_ec2_query(child))
    return out
