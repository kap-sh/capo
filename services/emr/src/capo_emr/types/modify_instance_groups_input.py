"""Generated from Smithy shape ``com.amazonaws.emr#ModifyInstanceGroupsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_id
    import capo_emr.types.instance_group_modify_config_list


class ModifyInstanceGroupsInput(TypedDict, closed=True):
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>The ID of the cluster to which the instance group belongs.</p>"""
    instance_groups: NotRequired[
        "capo_emr.types.instance_group_modify_config_list.InstanceGroupModifyConfigList"
    ]
    """<p>Instance groups to change.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModifyInstanceGroupsInput) -> dict:
    out: dict = {}
    if "cluster_id" in value:
        out["ClusterId"] = value["cluster_id"]
    if "instance_groups" in value:
        import capo_emr.types.instance_group_modify_config_list

        out["InstanceGroups"] = (
            capo_emr.types.instance_group_modify_config_list._serialize_aws_json_1_1(
                value["instance_groups"]
            )
        )
    return out
