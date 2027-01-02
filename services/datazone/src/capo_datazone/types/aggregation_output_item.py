"""Generated from Smithy shape ``com.amazonaws.datazone#AggregationOutputItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.aggregation_attribute_display_value
    import capo_datazone.types.aggregation_attribute_value


class AggregationOutputItem(TypedDict, closed=True):
    value: NotRequired[
        "capo_datazone.types.aggregation_attribute_value.AggregationAttributeValue"
    ]
    """<p>The attribute value of the aggregation output item.</p>"""
    count: NotRequired["int"]
    """<p>The count of the aggregation output item.</p>"""
    display_value: NotRequired[
        "capo_datazone.types.aggregation_attribute_display_value.AggregationAttributeDisplayValue"
    ]
    """<p>The display value of the aggregation. If the attribute being aggregated corresponds to the id of a public resource, the service automatically resolves the id to the provided display value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AggregationOutputItem:
    out: AggregationOutputItem = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("displayValue") is not None:
        out["display_value"] = data["displayValue"]
    return out
