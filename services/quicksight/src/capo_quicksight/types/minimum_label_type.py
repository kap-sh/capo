"""Generated from Smithy shape ``com.amazonaws.quicksight#MinimumLabelType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.visibility


class MinimumLabelType(TypedDict, closed=True):
    visibility: NotRequired["capo_quicksight.types.visibility.Visibility"]
    """<p>The visibility of the minimum label.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MinimumLabelType) -> dict:
    out: dict = {}
    if "visibility" in value:
        import capo_quicksight.types.visibility

        out["Visibility"] = capo_quicksight.types.visibility._serialize_json(
            value["visibility"]
        )
    return out


def _deserialize_json(data: dict) -> MinimumLabelType:
    out: MinimumLabelType = {}  # type: ignore[typeddict-item]
    if data.get("Visibility") is not None:
        import capo_quicksight.types.visibility

        out["visibility"] = capo_quicksight.types.visibility._deserialize_json(
            data["Visibility"]
        )
    return out
