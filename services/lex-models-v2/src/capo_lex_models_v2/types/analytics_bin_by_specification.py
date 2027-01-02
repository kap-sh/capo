"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#AnalyticsBinBySpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_bin_by_name
    import capo_lex_models_v2.types.analytics_interval
    import capo_lex_models_v2.types.analytics_sort_order


class AnalyticsBinBySpecification(TypedDict, closed=True):
    name: "capo_lex_models_v2.types.analytics_bin_by_name.AnalyticsBinByName"
    """<p>Specifies the time metric by which to bin the analytics data.</p>"""
    interval: "capo_lex_models_v2.types.analytics_interval.AnalyticsInterval"
    """<p>Specifies the interval of time by which to bin the analytics data.</p>"""
    order: NotRequired[
        "capo_lex_models_v2.types.analytics_sort_order.AnalyticsSortOrder"
    ]
    """<p>Specifies whether to bin the analytics data in ascending or descending order. If this field is left blank, the default order is by the key of the bin in descending order.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsBinBySpecification) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.analytics_bin_by_name

    out["name"] = capo_lex_models_v2.types.analytics_bin_by_name._serialize_json(
        value["name"]
    )
    import capo_lex_models_v2.types.analytics_interval

    out["interval"] = capo_lex_models_v2.types.analytics_interval._serialize_json(
        value["interval"]
    )
    if "order" in value:
        import capo_lex_models_v2.types.analytics_sort_order

        out["order"] = capo_lex_models_v2.types.analytics_sort_order._serialize_json(
            value["order"]
        )
    return out
