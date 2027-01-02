"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetAgentContextResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_wellarchitected.errors import DeserializationError

if TYPE_CHECKING:
    import capo_wellarchitected.types.context_summary


class GetAgentContextResponse(TypedDict, closed=True):
    context: "capo_wellarchitected.types.context_summary.ContextSummary"
    """<p>The retrieved context summary.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAgentContextResponse:
    out: GetAgentContextResponse = {}  # type: ignore[typeddict-item]
    if data.get("context") is not None:
        import capo_wellarchitected.types.context_summary

        out["context"] = capo_wellarchitected.types.context_summary._deserialize_json(
            data["context"]
        )
    else:
        raise DeserializationError("GetAgentContextResponse.context required")
    return out


def _redact_sensitive(value: GetAgentContextResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "context" in value:
        import capo_wellarchitected.types.context_summary

        out["context"] = capo_wellarchitected.types.context_summary._redact_sensitive(
            value["context"]
        )
    return out
