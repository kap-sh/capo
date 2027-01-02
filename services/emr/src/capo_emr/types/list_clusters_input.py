"""Generated from Smithy shape ``com.amazonaws.emr#ListClustersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_state_list
    import capo_emr.types.date
    import capo_emr.types.marker


class ListClustersInput(TypedDict, closed=True):
    created_after: NotRequired["capo_emr.types.date.Date"]
    """<p>The creation date and time beginning value filter for listing clusters.</p>"""
    created_before: NotRequired["capo_emr.types.date.Date"]
    """<p>The creation date and time end value filter for listing clusters.</p>"""
    cluster_states: NotRequired["capo_emr.types.cluster_state_list.ClusterStateList"]
    """<p>The cluster state filters to apply when listing clusters. Clusters that change state while this action runs may be not be returned as expected in the list of clusters.</p>"""
    marker: NotRequired["capo_emr.types.marker.Marker"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListClustersInput) -> dict:
    out: dict = {}
    if "created_after" in value:
        import capo_emr.types.date

        out["CreatedAfter"] = capo_emr.types.date._serialize_aws_json_1_1(
            value["created_after"]
        )
    if "created_before" in value:
        import capo_emr.types.date

        out["CreatedBefore"] = capo_emr.types.date._serialize_aws_json_1_1(
            value["created_before"]
        )
    if "cluster_states" in value:
        import capo_emr.types.cluster_state_list

        out["ClusterStates"] = (
            capo_emr.types.cluster_state_list._serialize_aws_json_1_1(
                value["cluster_states"]
            )
        )
    if "marker" in value:
        out["Marker"] = value["marker"]
    return out
