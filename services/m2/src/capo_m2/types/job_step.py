"""Generated from Smithy shape ``com.amazonaws.m2#JobStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.boolean
    import capo_m2.types.integer
    import capo_m2.types.timestamp


class JobStep(TypedDict, closed=True):
    step_number: "capo_m2.types.integer.Integer"
    """<p>The number of a step.</p>"""
    step_name: NotRequired["str"]
    """<p>The name of a step.</p>"""
    proc_step_number: "capo_m2.types.integer.Integer"
    """<p>The number of a procedure step.</p>"""
    proc_step_name: NotRequired["str"]
    """<p>The name of a procedure step.</p>"""
    step_cond_code: NotRequired["str"]
    """<p>The condition code of a step.</p>"""
    step_restartable: "capo_m2.types.boolean.Boolean"
    """<p>Specifies if a step can be restarted or not.</p>"""
    step_checkpoint: NotRequired["capo_m2.types.integer.Integer"]
    """<p>A registered step-level checkpoint identifier that can be used for restarting an Amazon Web Services Blu Age application batch job.</p>"""
    step_checkpoint_status: NotRequired["str"]
    """<p>The step-level checkpoint status for an Amazon Web Services Blu Age application batch job.</p>"""
    step_checkpoint_time: NotRequired["capo_m2.types.timestamp.Timestamp"]
    """<p>The step-level checkpoint status for an Amazon Web Services Blu Age application batch job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobStep:
    out: JobStep = {}  # type: ignore[typeddict-item]
    if data.get("stepNumber") is not None:
        out["step_number"] = data["stepNumber"]
    else:
        out["step_number"] = 0
    if data.get("stepName") is not None:
        out["step_name"] = data["stepName"]
    if data.get("procStepNumber") is not None:
        out["proc_step_number"] = data["procStepNumber"]
    else:
        out["proc_step_number"] = 0
    if data.get("procStepName") is not None:
        out["proc_step_name"] = data["procStepName"]
    if data.get("stepCondCode") is not None:
        out["step_cond_code"] = data["stepCondCode"]
    if data.get("stepRestartable") is not None:
        out["step_restartable"] = data["stepRestartable"]
    else:
        out["step_restartable"] = False
    if data.get("stepCheckpoint") is not None:
        out["step_checkpoint"] = data["stepCheckpoint"]
    if data.get("stepCheckpointStatus") is not None:
        out["step_checkpoint_status"] = data["stepCheckpointStatus"]
    if data.get("stepCheckpointTime") is not None:
        import capo_m2.types.timestamp

        out["step_checkpoint_time"] = capo_m2.types.timestamp._deserialize_json(
            data["stepCheckpointTime"]
        )
    return out
