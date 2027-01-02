"""Generated from Smithy shape ``com.amazonaws.securityhub#FindingsTrendsCompositeFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.allowed_operators
    import capo_securityhub.types.findings_trends_composite_filter_list
    import capo_securityhub.types.findings_trends_string_filter_list


class FindingsTrendsCompositeFilter(TypedDict, closed=True):
    string_filters: NotRequired[
        "capo_securityhub.types.findings_trends_string_filter_list.FindingsTrendsStringFilterList"
    ]
    """<p>A list of string filters that apply to findings trend data fields.</p>"""
    nested_composite_filters: NotRequired[
        "capo_securityhub.types.findings_trends_composite_filter_list.FindingsTrendsCompositeFilterList"
    ]
    """<p>A list of nested composite filters that you can use to create complex filter conditions for findings trend data.</p>"""
    operator: NotRequired["capo_securityhub.types.allowed_operators.AllowedOperators"]
    """<p>The logical operator (AND, OR) to apply between the string filters and nested composite filters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FindingsTrendsCompositeFilter) -> dict:
    out: dict = {}
    if "string_filters" in value:
        import capo_securityhub.types.findings_trends_string_filter_list

        out["StringFilters"] = (
            capo_securityhub.types.findings_trends_string_filter_list._serialize_json(
                value["string_filters"]
            )
        )
    if "nested_composite_filters" in value:
        import capo_securityhub.types.findings_trends_composite_filter_list

        out["NestedCompositeFilters"] = (
            capo_securityhub.types.findings_trends_composite_filter_list._serialize_json(
                value["nested_composite_filters"]
            )
        )
    if "operator" in value:
        import capo_securityhub.types.allowed_operators

        out["Operator"] = capo_securityhub.types.allowed_operators._serialize_json(
            value["operator"]
        )
    return out
