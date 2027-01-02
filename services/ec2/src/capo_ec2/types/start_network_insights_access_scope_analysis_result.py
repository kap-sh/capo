"""Generated from Smithy shape ``com.amazonaws.ec2#StartNetworkInsightsAccessScopeAnalysisResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_insights_access_scope_analysis


class StartNetworkInsightsAccessScopeAnalysisResult(TypedDict, closed=True):
    network_insights_access_scope_analysis: NotRequired[
        "capo_ec2.types.network_insights_access_scope_analysis.NetworkInsightsAccessScopeAnalysis"
    ]
    """<p>The Network Access Scope analysis.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> StartNetworkInsightsAccessScopeAnalysisResult:
    out: StartNetworkInsightsAccessScopeAnalysisResult = {}  # type: ignore[typeddict-item]
    child_network_insights_access_scope_analysis = el.find(
        "networkInsightsAccessScopeAnalysis"
    )
    if child_network_insights_access_scope_analysis is not None:
        import capo_ec2.types.network_insights_access_scope_analysis

        out["network_insights_access_scope_analysis"] = (
            capo_ec2.types.network_insights_access_scope_analysis._deserialize_ec2_query(
                child_network_insights_access_scope_analysis
            )
        )
    return out
