"""Generated from Smithy shape ``com.amazonaws.amplify#GenerateAccessLogsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.log_url


class GenerateAccessLogsResult(TypedDict, closed=True):
    log_url: NotRequired["capo_amplify.types.log_url.LogUrl"]
    """<p>The pre-signed URL for the requested access logs. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GenerateAccessLogsResult:
    out: GenerateAccessLogsResult = {}  # type: ignore[typeddict-item]
    if data.get("logUrl") is not None:
        out["log_url"] = data["logUrl"]
    return out
