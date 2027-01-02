"""Generated from Smithy shape ``com.amazonaws.securityhub#InsightResultValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class InsightResultValue(TypedDict, closed=True):
    group_by_attribute_value: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The value of the attribute that the findings are grouped by for the insight whose results are returned by the <code>GetInsightResults</code> operation.</p>"""
    count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings returned for each <code>GroupByAttributeValue</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InsightResultValue:
    out: InsightResultValue = {}  # type: ignore[typeddict-item]
    if data.get("GroupByAttributeValue") is not None:
        out["group_by_attribute_value"] = data["GroupByAttributeValue"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    return out
