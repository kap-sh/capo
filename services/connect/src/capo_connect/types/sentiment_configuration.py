"""Generated from Smithy shape ``com.amazonaws.connect#SentimentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.behavior


class SentimentConfiguration(TypedDict, closed=True):
    behavior: "capo_connect.types.behavior.Behavior"
    """<p>Controls whether sentiment analysis is applied to the analytics output. Valid values: <code>Enable</code> | <code>Disable</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SentimentConfiguration) -> dict:
    out: dict = {}
    import capo_connect.types.behavior

    out["Behavior"] = capo_connect.types.behavior._serialize_json(value["behavior"])
    return out
