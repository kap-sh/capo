"""Generated from Smithy shape ``com.amazonaws.rds#RecommendedActionParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.string


class RecommendedActionParameter(TypedDict, closed=True):
    key: NotRequired["capo_rds.types.string.String"]
    """<p>The key of the parameter to use with the <code>RecommendedAction</code> API operation.</p>"""
    value: NotRequired["capo_rds.types.string.String"]
    """<p>The value of the parameter to use with the <code>RecommendedAction</code> API operation.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecommendedActionParameter:
    out: RecommendedActionParameter = {}  # type: ignore[typeddict-item]
    child_key = el.find("Key")
    if child_key is not None:
        out["key"] = str(child_key.text or "")
    child_value = el.find("Value")
    if child_value is not None:
        out["value"] = str(child_value.text or "")
    return out
