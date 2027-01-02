"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#Source``."""

from typing_extensions import NotRequired, TypedDict


class Source(TypedDict, closed=True):
    type: NotRequired["str"]
    """<p>The plugin name of the source, such as <code>cloudwatch_logs</code> or <code>s3</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Source:
    out: Source = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
