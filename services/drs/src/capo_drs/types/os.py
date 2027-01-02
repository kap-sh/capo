"""Generated from Smithy shape ``com.amazonaws.drs#OS``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.bounded_string


class OS(TypedDict, closed=True):
    full_string: NotRequired["capo_drs.types.bounded_string.BoundedString"]
    """<p>The long name of the Operating System.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> OS:
    out: OS = {}  # type: ignore[typeddict-item]
    if data.get("fullString") is not None:
        out["full_string"] = data["fullString"]
    return out
