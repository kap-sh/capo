"""Generated from Smithy shape ``com.amazonaws.iotwireless#UpdateAbpV1_1``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.f_cnt_start


class UpdateAbpV1_1(TypedDict, closed=True):
    f_cnt_start: NotRequired["capo_iot_wireless.types.f_cnt_start.FCntStart"]
    """<p>The FCnt init value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAbpV1_1) -> dict:
    out: dict = {}
    if "f_cnt_start" in value:
        out["FCntStart"] = value["f_cnt_start"]
    return out
