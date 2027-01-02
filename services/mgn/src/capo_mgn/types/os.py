"""Generated from Smithy shape ``com.amazonaws.mgn#OS``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.bounded_string


class OS(TypedDict, closed=True):
    full_string: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>OS full string.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OS:
    out: OS = {}  # type: ignore[typeddict-item]
    if data.get("fullString") is not None:
        out["full_string"] = data["fullString"]
    return out
