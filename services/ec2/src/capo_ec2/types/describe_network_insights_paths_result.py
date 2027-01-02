"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNetworkInsightsPathsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.network_insights_path_list
    import capo_ec2.types.string


class DescribeNetworkInsightsPathsResult(TypedDict, closed=True):
    network_insights_paths: NotRequired[
        "capo_ec2.types.network_insights_path_list.NetworkInsightsPathList"
    ]
    """<p>Information about the paths.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeNetworkInsightsPathsResult:
    out: DescribeNetworkInsightsPathsResult = {}  # type: ignore[typeddict-item]
    child_network_insights_paths = el.find("networkInsightsPathSet")
    if child_network_insights_paths is not None:
        import capo_ec2.types.network_insights_path_list

        out["network_insights_paths"] = (
            capo_ec2.types.network_insights_path_list._deserialize_ec2_query(
                child_network_insights_paths
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
