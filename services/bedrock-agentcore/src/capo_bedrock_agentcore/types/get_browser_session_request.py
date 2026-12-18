"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#GetBrowserSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.browser_session_id


class GetBrowserSessionRequest(TypedDict, closed=True):
    browser_identifier: "str"
    """<p>The unique identifier of the browser associated with the session.</p>"""
    session_id: "capo_bedrock_agentcore.types.browser_session_id.BrowserSessionId"
    """<p>The unique identifier of the browser session to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBrowserSessionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetBrowserSessionRequest:
    out: GetBrowserSessionRequest = {}  # type: ignore[typeddict-item]
    if data.get("browserIdentifier") is not None:
        out["browser_identifier"] = data["browserIdentifier"]
    else:
        out["browser_identifier"] = ""
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    return out
