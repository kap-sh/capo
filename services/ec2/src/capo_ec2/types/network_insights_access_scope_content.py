"""Generated from Smithy shape ``com.amazonaws.ec2#NetworkInsightsAccessScopeContent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.access_scope_path_list
    import capo_ec2.types.network_insights_access_scope_id


class NetworkInsightsAccessScopeContent(TypedDict, closed=True):
    network_insights_access_scope_id: NotRequired[
        "capo_ec2.types.network_insights_access_scope_id.NetworkInsightsAccessScopeId"
    ]
    """<p>The ID of the Network Access Scope.</p>"""
    match_paths: NotRequired[
        "capo_ec2.types.access_scope_path_list.AccessScopePathList"
    ]
    """<p>The paths to match.</p>"""
    exclude_paths: NotRequired[
        "capo_ec2.types.access_scope_path_list.AccessScopePathList"
    ]
    """<p>The paths to exclude.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NetworkInsightsAccessScopeContent:
    out: NetworkInsightsAccessScopeContent = {}  # type: ignore[typeddict-item]
    child_network_insights_access_scope_id = el.find("networkInsightsAccessScopeId")
    if child_network_insights_access_scope_id is not None:
        out["network_insights_access_scope_id"] = str(
            child_network_insights_access_scope_id.text or ""
        )
    child_match_paths = el.find("matchPathSet")
    if child_match_paths is not None:
        import capo_ec2.types.access_scope_path_list

        out["match_paths"] = (
            capo_ec2.types.access_scope_path_list._deserialize_ec2_query(
                child_match_paths
            )
        )
    child_exclude_paths = el.find("excludePathSet")
    if child_exclude_paths is not None:
        import capo_ec2.types.access_scope_path_list

        out["exclude_paths"] = (
            capo_ec2.types.access_scope_path_list._deserialize_ec2_query(
                child_exclude_paths
            )
        )
    return out
