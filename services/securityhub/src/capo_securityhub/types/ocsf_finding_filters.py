"""Generated from Smithy shape ``com.amazonaws.securityhub#OcsfFindingFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.allowed_operators
    import capo_securityhub.types.composite_filter_list


class OcsfFindingFilters(TypedDict, closed=True):
    composite_filters: NotRequired[
        "capo_securityhub.types.composite_filter_list.CompositeFilterList"
    ]
    """<p>Enables the creation of complex filtering conditions by combining filter criteria.</p>"""
    composite_operator: NotRequired[
        "capo_securityhub.types.allowed_operators.AllowedOperators"
    ]
    """<p>The logical operators used to combine the filtering on multiple <code>CompositeFilters</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OcsfFindingFilters) -> dict:
    out: dict = {}
    if "composite_filters" in value:
        import capo_securityhub.types.composite_filter_list

        out["CompositeFilters"] = (
            capo_securityhub.types.composite_filter_list._serialize_json(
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


def _deserialize_json(data: dict) -> OcsfFindingFilters:
    out: OcsfFindingFilters = {}  # type: ignore[typeddict-item]
    if data.get("CompositeFilters") is not None:
        import capo_securityhub.types.composite_filter_list

        out["composite_filters"] = (
            capo_securityhub.types.composite_filter_list._deserialize_json(
                data["CompositeFilters"]
            )
        )
    if data.get("CompositeOperator") is not None:
        import capo_securityhub.types.allowed_operators

        out["composite_operator"] = (
            capo_securityhub.types.allowed_operators._deserialize_json(
                data["CompositeOperator"]
            )
        )
    return out
