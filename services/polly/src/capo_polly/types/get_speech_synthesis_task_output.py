"""Generated from Smithy shape ``com.amazonaws.polly#GetSpeechSynthesisTaskOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.synthesis_task


class GetSpeechSynthesisTaskOutput(TypedDict, closed=True):
    synthesis_task: NotRequired["capo_polly.types.synthesis_task.SynthesisTask"]
    """<p>SynthesisTask object that provides information from the requested task, including output format, creation time, task status, and so on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSpeechSynthesisTaskOutput:
    out: GetSpeechSynthesisTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("SynthesisTask") is not None:
        import capo_polly.types.synthesis_task

        out["synthesis_task"] = capo_polly.types.synthesis_task._deserialize_json(
            data["SynthesisTask"]
        )
    return out
