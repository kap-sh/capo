"""Generated from Smithy shape ``com.amazonaws.mgn#CPU``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.bounded_string
    import capo_mgn.types.positive_integer


class CPU(TypedDict, closed=True):
    cores: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>The number of CPU cores on the source server.</p>"""
    model_name: NotRequired["capo_mgn.types.bounded_string.BoundedString"]
    """<p>The source server's CPU model name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CPU:
    out: CPU = {}  # type: ignore[typeddict-item]
    if data.get("cores") is not None:
        out["cores"] = data["cores"]
    else:
        out["cores"] = 0
    if data.get("modelName") is not None:
        out["model_name"] = data["modelName"]
    return out
