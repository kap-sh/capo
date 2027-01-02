"""Generated from Smithy shape ``com.amazonaws.workspacesweb#GetSessionLoggerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn


class GetSessionLoggerRequest(TypedDict, closed=True):
    session_logger_arn: "capo_workspaces_web.types.arn.ARN"
    """<p>The ARN of the session logger.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSessionLoggerRequest) -> dict:
    out: dict = {}
    return out
