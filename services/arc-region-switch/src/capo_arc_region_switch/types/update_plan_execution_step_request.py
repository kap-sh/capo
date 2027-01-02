"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#UpdatePlanExecutionStepRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.execution_comment
    import capo_arc_region_switch.types.execution_id
    import capo_arc_region_switch.types.plan_arn
    import capo_arc_region_switch.types.update_plan_execution_step_action


class UpdatePlanExecutionStepRequest(TypedDict, closed=True):
    plan_arn: "capo_arc_region_switch.types.plan_arn.PlanArn"
    """<p>The Amazon Resource Name (ARN) of the plan containing the execution step to update.</p>"""
    execution_id: "capo_arc_region_switch.types.execution_id.ExecutionId"
    """<p>The unique identifier of the plan execution containing the step to update.</p>"""
    comment: "capo_arc_region_switch.types.execution_comment.ExecutionComment"
    """<p>An optional comment about the plan execution.</p>"""
    step_name: "str"
    """<p>The name of the execution step to update.</p>"""
    action_to_take: "capo_arc_region_switch.types.update_plan_execution_step_action.UpdatePlanExecutionStepAction"
    """<p>The updated action to take for the step. This can be used to skip or retry a step.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdatePlanExecutionStepRequest) -> dict:
    out: dict = {}
    out["planArn"] = value["plan_arn"]
    out["executionId"] = value["execution_id"]
    out["comment"] = value["comment"]
    out["stepName"] = value["step_name"]
    import capo_arc_region_switch.types.update_plan_execution_step_action

    out["actionToTake"] = (
        capo_arc_region_switch.types.update_plan_execution_step_action._serialize_aws_json_1_0(
            value["action_to_take"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePlanExecutionStepRequest) -> dict:
    out: dict = {}
    out["planArn"] = value["plan_arn"]
    out["executionId"] = value["execution_id"]
    out["comment"] = value["comment"]
    out["stepName"] = value["step_name"]
    import capo_arc_region_switch.types.update_plan_execution_step_action

    out["actionToTake"] = (
        capo_arc_region_switch.types.update_plan_execution_step_action._serialize_cbor(
            value["action_to_take"]
        )
    )
    return out
