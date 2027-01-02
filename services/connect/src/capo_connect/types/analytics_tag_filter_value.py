"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsTagFilterValue``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.string


class AnalyticsTagFilterValue(TypedDict, closed=True):
    key: "capo_connect.types.string.String"
    """<p>The tag key.</p>"""
    value: "capo_connect.types.string.String"
    """<p>The tag value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsTagFilterValue) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> AnalyticsTagFilterValue:
    out: AnalyticsTagFilterValue = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    return out
