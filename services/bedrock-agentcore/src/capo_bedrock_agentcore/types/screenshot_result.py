"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ScreenshotResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.browser_action_status


class ScreenshotResult(TypedDict, closed=True):
    status: "capo_bedrock_agentcore.types.browser_action_status.BrowserActionStatus"
    """<p>The status of the action execution.</p>"""
    error: NotRequired["str"]
    """<p>The error message. Present only when the action failed.</p>"""
    data: NotRequired["bytes"]
    """<p>The base64-encoded image data. Present only when the action succeeded.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ScreenshotResult:
    out: ScreenshotResult = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_bedrock_agentcore.types.browser_action_status

        out["status"] = (
            capo_bedrock_agentcore.types.browser_action_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock_agentcore.types.browser_action_status.BrowserActionStatus", ""
        )
    if data.get("error") is not None:
        out["error"] = data["error"]
    if data.get("data") is not None:
        import capo_bedrock_agentcore.types._prelude.blob

        out["data"] = capo_bedrock_agentcore.types._prelude.blob._deserialize_json(
            data["data"]
        )
    return out
