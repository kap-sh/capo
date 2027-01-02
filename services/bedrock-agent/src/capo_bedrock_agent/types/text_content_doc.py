"""Generated from Smithy shape ``com.amazonaws.bedrockagent#TextContentDoc``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent.types.data


class TextContentDoc(TypedDict, closed=True):
    data: "capo_bedrock_agent.types.data.Data"
    """<p>The text of the content.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TextContentDoc) -> dict:
    out: dict = {}
    out["data"] = value["data"]
    return out


def _redact_sensitive(value: TextContentDoc) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "data" in value:
        out["data"] = "*** Sensitive Data Redacted ***"
    return out
