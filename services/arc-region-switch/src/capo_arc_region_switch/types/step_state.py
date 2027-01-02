"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#StepState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_arc_region_switch.types.execution_mode
    import capo_arc_region_switch.types.step_name
    import capo_arc_region_switch.types.step_status


class StepState(TypedDict, closed=True):
    name: NotRequired["capo_arc_region_switch.types.step_name.StepName"]
    """<p>The name of a step in a workflow.</p>"""
    status: NotRequired["capo_arc_region_switch.types.step_status.StepStatus"]
    """<p>The status of a step in a workflow. For example, a status might be Completed or Pending Approval.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The timestamp when a step started execution.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The timestamp when a step endeded execution.</p>"""
    step_mode: NotRequired["capo_arc_region_switch.types.execution_mode.ExecutionMode"]
    """<p>The mode for a step execution. The mode can be Graceful or Ungraceful.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StepState:
    out: StepState = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        import capo_arc_region_switch.types.step_status

        out["status"] = (
            capo_arc_region_switch.types.step_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("startTime") is not None:
        import capo_arc_region_switch.types._prelude.timestamp

        out["start_time"] = (
            capo_arc_region_switch.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_arc_region_switch.types._prelude.timestamp

        out["end_time"] = (
            capo_arc_region_switch.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["endTime"]
            )
        )
    if data.get("stepMode") is not None:
        import capo_arc_region_switch.types.execution_mode

        out["step_mode"] = (
            capo_arc_region_switch.types.execution_mode._deserialize_aws_json_1_0(
                data["stepMode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> StepState:
    out: StepState = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("status") is not None:
        import capo_arc_region_switch.types.step_status

        out["status"] = capo_arc_region_switch.types.step_status._deserialize_cbor(
            data["status"]
        )
    if data.get("startTime") is not None:
        import capo_arc_region_switch.types._prelude.timestamp

        out["start_time"] = (
            capo_arc_region_switch.types._prelude.timestamp._deserialize_cbor(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_arc_region_switch.types._prelude.timestamp

        out["end_time"] = (
            capo_arc_region_switch.types._prelude.timestamp._deserialize_cbor(
                data["endTime"]
            )
        )
    if data.get("stepMode") is not None:
        import capo_arc_region_switch.types.execution_mode

        out["step_mode"] = (
            capo_arc_region_switch.types.execution_mode._deserialize_cbor(
                data["stepMode"]
            )
        )
    return out
