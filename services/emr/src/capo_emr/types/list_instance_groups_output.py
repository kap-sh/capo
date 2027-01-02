"""Generated from Smithy shape ``com.amazonaws.emr#ListInstanceGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.instance_group_list
    import capo_emr.types.marker


class ListInstanceGroupsOutput(TypedDict, closed=True):
    instance_groups: NotRequired["capo_emr.types.instance_group_list.InstanceGroupList"]
    """<p>The list of instance groups for the cluster and given filters.</p>"""
    marker: NotRequired["capo_emr.types.marker.Marker"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInstanceGroupsOutput:
    out: ListInstanceGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("InstanceGroups") is not None:
        import capo_emr.types.instance_group_list

        out["instance_groups"] = (
            capo_emr.types.instance_group_list._deserialize_aws_json_1_1(
                data["InstanceGroups"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
