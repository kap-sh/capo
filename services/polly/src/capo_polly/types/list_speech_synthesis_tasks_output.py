"""Generated from Smithy shape ``com.amazonaws.polly#ListSpeechSynthesisTasksOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_polly.types.next_token
    import capo_polly.types.synthesis_tasks


class ListSpeechSynthesisTasksOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_polly.types.next_token.NextToken"]
    """<p>An opaque pagination token returned from the previous List operation in this request. If present, this indicates where to continue the listing.</p>"""
    synthesis_tasks: NotRequired["capo_polly.types.synthesis_tasks.SynthesisTasks"]
    """<p>List of SynthesisTask objects that provides information from the specified task in the list request, including output format, creation time, task status, and so on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSpeechSynthesisTasksOutput:
    out: ListSpeechSynthesisTasksOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("SynthesisTasks") is not None:
        import capo_polly.types.synthesis_tasks

        out["synthesis_tasks"] = capo_polly.types.synthesis_tasks._deserialize_json(
            data["SynthesisTasks"]
        )
    return out
