"""Generated from Smithy shape ``com.amazonaws.connect#AnswerMachineDetectionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.boolean


class AnswerMachineDetectionConfig(TypedDict, closed=True):
    enable_answer_machine_detection: "capo_connect.types.boolean.Boolean"
    """<p>The flag to indicate if answer machine detection analysis needs to be performed for a voice call. If set to <code>true</code>, <code>TrafficType</code> must be set as <code>CAMPAIGN</code>. </p>"""
    await_answer_machine_prompt: "capo_connect.types.boolean.Boolean"
    """<p>Wait for the answering machine prompt.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnswerMachineDetectionConfig) -> dict:
    out: dict = {}
    out["EnableAnswerMachineDetection"] = value.get(
        "enable_answer_machine_detection", False
    )
    out["AwaitAnswerMachinePrompt"] = value.get("await_answer_machine_prompt", False)
    return out
