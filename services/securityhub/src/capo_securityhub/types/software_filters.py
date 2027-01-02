"""Generated from Smithy shape ``com.amazonaws.securityhub#SoftwareFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.allowed_operators
    import capo_securityhub.types.software_composite_filter_list


class SoftwareFilters(TypedDict, closed=True):
    composite_filters: NotRequired[
        "capo_securityhub.types.software_composite_filter_list.SoftwareCompositeFilterList"
    ]
    """<p>A collection of complex filtering conditions that can be applied to software packages.</p>"""
    composite_operator: NotRequired[
        "capo_securityhub.types.allowed_operators.AllowedOperators"
    ]
    """<p>The logical operator used to combine multiple filter conditions in the structure.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SoftwareFilters) -> dict:
    out: dict = {}
    if "composite_filters" in value:
        import capo_securityhub.types.software_composite_filter_list

        out["CompositeFilters"] = (
            capo_securityhub.types.software_composite_filter_list._serialize_json(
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
