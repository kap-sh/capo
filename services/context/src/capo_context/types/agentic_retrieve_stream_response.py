"""Generated from Smithy shape ``com.amazonaws.context#AgenticRetrieveStreamResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.agentic_retrieve_stream_output


class AgenticRetrieveStreamResponse(TypedDict, closed=True):
    stream: (
        "capo_context.types.agentic_retrieve_stream_output.AgenticRetrieveStreamOutput"
    )
    """<p>The events of the retrieval, in order: progress events while the agent context is searched, chunks of the answer as it is written, and a final result with the answer and the retrieved context. An error event ends the stream.</p>"""


def _redact_sensitive(value: AgenticRetrieveStreamResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "stream" in value:
        out["stream"] = "*** Streaming Data Redacted ***"
    return out
