"""Generated from Smithy shape ``com.amazonaws.emr#ListInstancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.instance_list
    import capo_emr.types.marker


class ListInstancesOutput(TypedDict, closed=True):
    instances: NotRequired["capo_emr.types.instance_list.InstanceList"]
    """<p>The list of instances for the cluster and given filters.</p>"""
    marker: NotRequired["capo_emr.types.marker.Marker"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInstancesOutput:
    out: ListInstancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Instances") is not None:
        import capo_emr.types.instance_list

        out["instances"] = capo_emr.types.instance_list._deserialize_aws_json_1_1(
            data["Instances"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
