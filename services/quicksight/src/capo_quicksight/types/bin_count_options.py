"""Generated from Smithy shape ``com.amazonaws.quicksight#BinCountOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.bin_count_value


class BinCountOptions(TypedDict, closed=True):
    value: NotRequired["capo_quicksight.types.bin_count_value.BinCountValue"]
    """<p>The options that determine the bin count value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BinCountOptions) -> dict:
    out: dict = {}
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> BinCountOptions:
    out: BinCountOptions = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
