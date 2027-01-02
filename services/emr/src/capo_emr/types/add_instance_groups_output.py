"""Generated from Smithy shape ``com.amazonaws.emr#AddInstanceGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.arn_type
    import capo_emr.types.instance_group_ids_list
    import capo_emr.types.xml_string_max_len256


class AddInstanceGroupsOutput(TypedDict, closed=True):
    job_flow_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The job flow ID in which the instance groups are added.</p>"""
    instance_group_ids: NotRequired[
        "capo_emr.types.instance_group_ids_list.InstanceGroupIdsList"
    ]
    """<p>Instance group IDs of the newly created instance groups.</p>"""
    cluster_arn: NotRequired["capo_emr.types.arn_type.ArnType"]
    """<p>The Amazon Resource Name of the cluster.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddInstanceGroupsOutput:
    out: AddInstanceGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("JobFlowId") is not None:
        out["job_flow_id"] = data["JobFlowId"]
    if data.get("InstanceGroupIds") is not None:
        import capo_emr.types.instance_group_ids_list

        out["instance_group_ids"] = (
            capo_emr.types.instance_group_ids_list._deserialize_aws_json_1_1(
                data["InstanceGroupIds"]
            )
        )
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    return out
