"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#ApprovePlanExecutionStepRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.approval
    import capo_arc_region_switch.types.execution_comment
    import capo_arc_region_switch.types.execution_id
    import capo_arc_region_switch.types.plan_arn
    import capo_arc_region_switch.types.step_name


class ApprovePlanExecutionStepRequest(TypedDict, closed=True):
    plan_arn: "capo_arc_region_switch.types.plan_arn.PlanArn"
    """<p>The Amazon Resource Name (ARN) of the plan.</p>"""
    execution_id: "capo_arc_region_switch.types.execution_id.ExecutionId"
    """<p>The execution identifier of a plan execution.</p>"""
    step_name: "capo_arc_region_switch.types.step_name.StepName"
    """<p>The name of a step in a plan execution.</p>"""
    approval: "capo_arc_region_switch.types.approval.Approval"
    """<p>The status of approval for a plan execution step. </p>"""
    comment: NotRequired[
        "capo_arc_region_switch.types.execution_comment.ExecutionComment"
    ]
    """<p>A comment that you can enter about a plan execution.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ApprovePlanExecutionStepRequest) -> dict:
    out: dict = {}
    out["planArn"] = value["plan_arn"]
    out["executionId"] = value["execution_id"]
    out["stepName"] = value["step_name"]
    import capo_arc_region_switch.types.approval

    out["approval"] = capo_arc_region_switch.types.approval._serialize_aws_json_1_0(
        value["approval"]
    )
    if "comment" in value:
        out["comment"] = value["comment"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ApprovePlanExecutionStepRequest) -> dict:
    out: dict = {}
    out["planArn"] = value["plan_arn"]
    out["executionId"] = value["execution_id"]
    out["stepName"] = value["step_name"]
    import capo_arc_region_switch.types.approval

    out["approval"] = capo_arc_region_switch.types.approval._serialize_cbor(
        value["approval"]
    )
    if "comment" in value:
        out["comment"] = value["comment"]
    return out
