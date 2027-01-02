"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourcesFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.allowed_operators
    import capo_securityhub.types.resources_composite_filter_list


class ResourcesFilters(TypedDict, closed=True):
    composite_filters: NotRequired[
        "capo_securityhub.types.resources_composite_filter_list.ResourcesCompositeFilterList"
    ]
    """<p>A collection of complex filtering conditions that can be applied to Amazon Web Services resources.</p>"""
    composite_operator: NotRequired[
        "capo_securityhub.types.allowed_operators.AllowedOperators"
    ]
    """<p>The logical operator used to combine multiple filter conditions in the structure.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResourcesFilters) -> dict:
    out: dict = {}
    if "composite_filters" in value:
        import capo_securityhub.types.resources_composite_filter_list

        out["CompositeFilters"] = (
            capo_securityhub.types.resources_composite_filter_list._serialize_json(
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


def _deserialize_json(data: dict) -> ResourcesFilters:
    out: ResourcesFilters = {}  # type: ignore[typeddict-item]
    if data.get("CompositeFilters") is not None:
        import capo_securityhub.types.resources_composite_filter_list

        out["composite_filters"] = (
            capo_securityhub.types.resources_composite_filter_list._deserialize_json(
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
