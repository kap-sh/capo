"""Generated from Smithy shape ``com.amazonaws.braket#SearchDevicesFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_braket.types.string256_list


class SearchDevicesFilter(TypedDict, closed=True):
    name: "str"
    """<p>The name of the device parameter to filter based on. Only <code>deviceArn</code> filter name is currently supported.</p>"""
    values: "capo_braket.types.string256_list.String256List"
    """<p>The values used to filter devices based on the filter name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchDevicesFilter) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_braket.types.string256_list

    out["values"] = capo_braket.types.string256_list._serialize_json(value["values"])
    return out
