"""Generated from Smithy shape ``com.amazonaws.macie2#DetectedDataDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string_min1_max128


class DetectedDataDetails(TypedDict, closed=True):
    value: NotRequired["capo_macie2.types.__string_min1_max128.__stringMin1Max128"]
    """<p>An occurrence of the specified type of sensitive data. Each occurrence contains 1-128 characters.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectedDataDetails:
    out: DetectedDataDetails = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
