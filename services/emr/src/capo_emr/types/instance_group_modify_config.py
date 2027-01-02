"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroupModifyConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.configuration_list
    import capo_emr.types.ec2_instance_ids_to_terminate_list
    import capo_emr.types.integer
    import capo_emr.types.reconfiguration_type
    import capo_emr.types.shrink_policy
    import capo_emr.types.xml_string_max_len256


class InstanceGroupModifyConfig(TypedDict, closed=True):
    instance_group_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>Unique ID of the instance group to modify.</p>"""
    instance_count: NotRequired["capo_emr.types.integer.Integer"]
    """<p>Target size for the instance group.</p>"""
    ec2_instance_ids_to_terminate: NotRequired[
        "capo_emr.types.ec2_instance_ids_to_terminate_list.EC2InstanceIdsToTerminateList"
    ]
    """<p>The Amazon EC2 InstanceIds to terminate. After you terminate the instances, the instance group will not return to its original requested size.</p>"""
    shrink_policy: NotRequired["capo_emr.types.shrink_policy.ShrinkPolicy"]
    """<p>Policy for customizing shrink operations.</p>"""
    reconfiguration_type: NotRequired[
        "capo_emr.types.reconfiguration_type.ReconfigurationType"
    ]
    """<p>Type of reconfiguration requested. Valid values are MERGE and OVERWRITE.</p>"""
    configurations: NotRequired["capo_emr.types.configuration_list.ConfigurationList"]
    """<p>A list of new or modified configurations to apply for an instance group.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceGroupModifyConfig) -> dict:
    out: dict = {}
    if "instance_group_id" in value:
        out["InstanceGroupId"] = value["instance_group_id"]
    if "instance_count" in value:
        out["InstanceCount"] = value["instance_count"]
    if "ec2_instance_ids_to_terminate" in value:
        import capo_emr.types.ec2_instance_ids_to_terminate_list

        out["EC2InstanceIdsToTerminate"] = (
            capo_emr.types.ec2_instance_ids_to_terminate_list._serialize_aws_json_1_1(
                value["ec2_instance_ids_to_terminate"]
            )
        )
    if "shrink_policy" in value:
        import capo_emr.types.shrink_policy

        out["ShrinkPolicy"] = capo_emr.types.shrink_policy._serialize_aws_json_1_1(
            value["shrink_policy"]
        )
    if "reconfiguration_type" in value:
        import capo_emr.types.reconfiguration_type

        out["ReconfigurationType"] = (
            capo_emr.types.reconfiguration_type._serialize_aws_json_1_1(
                value["reconfiguration_type"]
            )
        )
    if "configurations" in value:
        import capo_emr.types.configuration_list

        out["Configurations"] = (
            capo_emr.types.configuration_list._serialize_aws_json_1_1(
                value["configurations"]
            )
        )
    return out
