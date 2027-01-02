"""Generated from Smithy shape ``com.amazonaws.iotsitewise#PutLoggingOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.logging_options
    import capo_iotsitewise.types.workspace_name


class PutLoggingOptionsRequest(TypedDict, closed=True):
    logging_options: "capo_iotsitewise.types.logging_options.LoggingOptions"
    """<p>The logging options to set.</p>"""
    workspace_name: NotRequired["capo_iotsitewise.types.workspace_name.WorkspaceName"]
    """<p>The name of the workspace.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutLoggingOptionsRequest) -> dict:
    out: dict = {}
    import capo_iotsitewise.types.logging_options

    out["loggingOptions"] = capo_iotsitewise.types.logging_options._serialize_json(
        value["logging_options"]
    )
    if "workspace_name" in value:
        out["workspaceName"] = value["workspace_name"]
    return out
