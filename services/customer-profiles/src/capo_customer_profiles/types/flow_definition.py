"""Generated from Smithy shape ``com.amazonaws.customerprofiles#FlowDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.flow_description
    import capo_customer_profiles.types.flow_name
    import capo_customer_profiles.types.kms_arn
    import capo_customer_profiles.types.source_flow_config
    import capo_customer_profiles.types.tasks
    import capo_customer_profiles.types.trigger_config


class FlowDefinition(TypedDict, closed=True):
    description: NotRequired[
        "capo_customer_profiles.types.flow_description.FlowDescription"
    ]
    """<p>A description of the flow you want to create.</p>"""
    flow_name: "capo_customer_profiles.types.flow_name.FlowName"
    """<p>The specified name of the flow. Use underscores (_) or hyphens (-) only. Spaces are not allowed.</p>"""
    kms_arn: "capo_customer_profiles.types.kms_arn.KmsArn"
    """<p>The Amazon Resource Name of the AWS Key Management Service (KMS) key you provide for encryption.</p>"""
    source_flow_config: (
        "capo_customer_profiles.types.source_flow_config.SourceFlowConfig"
    )
    """<p>The configuration that controls how Customer Profiles retrieves data from the source.</p>"""
    tasks: "capo_customer_profiles.types.tasks.Tasks"
    """<p>A list of tasks that Customer Profiles performs while transferring the data in the flow run.</p>"""
    trigger_config: "capo_customer_profiles.types.trigger_config.TriggerConfig"
    """<p>The trigger settings that determine how and when the flow runs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FlowDefinition) -> dict:
    out: dict = {}
    if "description" in value:
        out["Description"] = value["description"]
    out["FlowName"] = value["flow_name"]
    out["KmsArn"] = value["kms_arn"]
    import capo_customer_profiles.types.source_flow_config

    out["SourceFlowConfig"] = (
        capo_customer_profiles.types.source_flow_config._serialize_json(
            value["source_flow_config"]
        )
    )
    import capo_customer_profiles.types.tasks

    out["Tasks"] = capo_customer_profiles.types.tasks._serialize_json(value["tasks"])
    import capo_customer_profiles.types.trigger_config

    out["TriggerConfig"] = capo_customer_profiles.types.trigger_config._serialize_json(
        value["trigger_config"]
    )
    return out
