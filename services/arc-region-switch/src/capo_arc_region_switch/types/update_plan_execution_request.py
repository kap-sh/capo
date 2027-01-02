"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#UpdatePlanExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.execution_comment
    import capo_arc_region_switch.types.execution_id
    import capo_arc_region_switch.types.plan_arn
    import capo_arc_region_switch.types.update_plan_execution_action


class UpdatePlanExecutionRequest(TypedDict, closed=True):
    plan_arn: "capo_arc_region_switch.types.plan_arn.PlanArn"
    """<p>The Amazon Resource Name (ARN) of the plan with the execution to update.</p>"""
    execution_id: "capo_arc_region_switch.types.execution_id.ExecutionId"
    """<p>The execution identifier of a plan execution.</p>"""
    action: "capo_arc_region_switch.types.update_plan_execution_action.UpdatePlanExecutionAction"
    """<p>The action specified for a plan execution, for example, Switch to Graceful or Pause.</p>"""
    comment: NotRequired[
        "capo_arc_region_switch.types.execution_comment.ExecutionComment"
    ]
    """<p>An optional comment about the plan execution.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdatePlanExecutionRequest) -> dict:
    out: dict = {}
    out["planArn"] = value["plan_arn"]
    out["executionId"] = value["execution_id"]
    import capo_arc_region_switch.types.update_plan_execution_action

    out["action"] = (
        capo_arc_region_switch.types.update_plan_execution_action._serialize_aws_json_1_0(
            value["action"]
        )
    )
    if "comment" in value:
        out["comment"] = value["comment"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePlanExecutionRequest) -> dict:
    out: dict = {}
    out["planArn"] = value["plan_arn"]
    out["executionId"] = value["execution_id"]
    import capo_arc_region_switch.types.update_plan_execution_action

    out["action"] = (
        capo_arc_region_switch.types.update_plan_execution_action._serialize_cbor(
            value["action"]
        )
    )
    if "comment" in value:
        out["comment"] = value["comment"]
    return out
