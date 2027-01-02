"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInsightsAccessScopeAnalysisList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_insights_access_scope_analysis

NetworkInsightsAccessScopeAnalysisList: TypeAlias = list[
    "capo_ec2.types.network_insights_access_scope_analysis.NetworkInsightsAccessScopeAnalysis"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInsightsAccessScopeAnalysisList:
    import capo_ec2.types.network_insights_access_scope_analysis

    out: NetworkInsightsAccessScopeAnalysisList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.network_insights_access_scope_analysis._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> NetworkInsightsAccessScopeAnalysisList:
    import capo_ec2.types.network_insights_access_scope_analysis

    out: NetworkInsightsAccessScopeAnalysisList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.network_insights_access_scope_analysis._deserialize_ec2_query(
                child
            )
        )
    return out
