"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesTrendsFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.allowed_operators
    import capo_securityhub.types.resources_trends_composite_filter_list


class ResourcesTrendsFilters(TypedDict, closed=True):
    composite_filters: NotRequired[
        "capo_securityhub.types.resources_trends_composite_filter_list.ResourcesTrendsCompositeFilterList"
    ]
    """<p>A list of composite filters to apply to the resources trend data.</p>"""
    composite_operator: NotRequired[
        "capo_securityhub.types.allowed_operators.AllowedOperators"
    ]
    """<p>The logical operator (AND, OR) to apply between multiple composite filters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcesTrendsFilters) -> dict:
    out: dict = {}
    if "composite_filters" in value:
        import capo_securityhub.types.resources_trends_composite_filter_list

        out["CompositeFilters"] = (
            capo_securityhub.types.resources_trends_composite_filter_list._serialize_json(
                value["composite_filters"]
            )
        )
    if "composite_operator" in value:
        import capo_securityhub.types.allowed_operators

        out["CompositeOperator"] = (
            capo_securityhub.types.allowed_operators._serialize_json(
                value["composite_operator"]
            )
        )
    return out
