"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisSegmentsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.categories_attribute_filter


class RealTimeContactAnalysisSegmentsFilter(TypedDict, closed=True):
    categories_attribute_filter: NotRequired[
        "capo_connect.types.categories_attribute_filter.CategoriesAttributeFilter"
    ]
    """<p>A filter applied to category segments based on the tags of the rules that create the matched categories. This filter applies only when <code>SegmentTypes</code> includes <code>Categories</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RealTimeContactAnalysisSegmentsFilter) -> dict:
    out: dict = {}
    if "categories_attribute_filter" in value:
        import capo_connect.types.categories_attribute_filter

        out["CategoriesAttributeFilter"] = (
            capo_connect.types.categories_attribute_filter._serialize_json(
                value["categories_attribute_filter"]
            )
        )
    return out
