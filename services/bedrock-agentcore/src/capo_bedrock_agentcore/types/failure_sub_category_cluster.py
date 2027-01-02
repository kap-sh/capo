"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#FailureSubCategoryCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.root_cause_cluster_list


class FailureSubCategoryCluster(TypedDict, closed=True):
    cluster_id: "int"
    """<p>The unique identifier of the failure subcategory cluster.</p>"""
    name: "str"
    """<p>The name of the failure subcategory.</p>"""
    description: "str"
    """<p>A description of the failure subcategory pattern.</p>"""
    affected_session_count: "int"
    """<p>The number of sessions affected by this failure subcategory.</p>"""
    root_causes: (
        "capo_bedrock_agentcore.types.root_cause_cluster_list.RootCauseClusterList"
    )
    """<p>The list of root cause clusters identified within this subcategory.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailureSubCategoryCluster:
    out: FailureSubCategoryCluster = {}  # type: ignore[typeddict-item]
    if data.get("clusterId") is not None:
        out["cluster_id"] = data["clusterId"]
    else:
        out["cluster_id"] = 0
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("affectedSessionCount") is not None:
        out["affected_session_count"] = data["affectedSessionCount"]
    else:
        out["affected_session_count"] = 0
    if data.get("rootCauses") is not None:
        import capo_bedrock_agentcore.types.root_cause_cluster_list

        out["root_causes"] = (
            capo_bedrock_agentcore.types.root_cause_cluster_list._deserialize_json(
                data["rootCauses"]
            )
        )
    else:
        out["root_causes"] = []
    return out
