"""Generated from Smithy shape ``com.amazonaws.quicksight#GutterStyle``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.boolean


class GutterStyle(TypedDict, closed=True):
    show: NotRequired["capo_quicksight.types.boolean.Boolean"]
    """<p>This Boolean value controls whether to display a gutter space between sheet tiles. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GutterStyle) -> dict:
    out: dict = {}
    if "show" in value:
        out["Show"] = value["show"]
    return out


def _deserialize_json(data: dict) -> GutterStyle:
    out: GutterStyle = {}  # type: ignore[typeddict-item]
    if data.get("Show") is not None:
        out["show"] = data["Show"]
    return out
