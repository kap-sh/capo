"""Generated from Smithy shape ``com.amazonaws.quicksight#MarginStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class MarginStyle(TypedDict, closed=True):
    show: NotRequired["capo_quicksight.types.boolean.Boolean"]
    """<p>This Boolean value controls whether to display sheet margins.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MarginStyle) -> dict:
    out: dict = {}
    if "show" in value:
        out["Show"] = value["show"]
    return out


def _deserialize_json(data: dict) -> MarginStyle:
    out: MarginStyle = {}  # type: ignore[typeddict-item]
    if data.get("Show") is not None:
        out["show"] = data["Show"]
    return out
