"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#PropertyFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.logical_operator
    import capo_sagemaker_geospatial.types.property_filters_list


class PropertyFilters(TypedDict, closed=True):
    properties: NotRequired[
        "capo_sagemaker_geospatial.types.property_filters_list.PropertyFiltersList"
    ]
    """<p>A list of Property Filters.</p>"""
    logical_operator: NotRequired[
        "capo_sagemaker_geospatial.types.logical_operator.LogicalOperator"
    ]
    """<p>The Logical Operator used to combine the Property Filters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PropertyFilters) -> dict:
    out: dict = {}
    if "properties" in value:
        import capo_sagemaker_geospatial.types.property_filters_list

        out["Properties"] = (
            capo_sagemaker_geospatial.types.property_filters_list._serialize_json(
                value["properties"]
            )
        )
    if "logical_operator" in value:
        out["LogicalOperator"] = value["logical_operator"]
    return out


def _deserialize_json(data: dict) -> PropertyFilters:
    out: PropertyFilters = {}  # type: ignore[typeddict-item]
    if data.get("Properties") is not None:
        import capo_sagemaker_geospatial.types.property_filters_list

        out["properties"] = (
            capo_sagemaker_geospatial.types.property_filters_list._deserialize_json(
                data["Properties"]
            )
        )
    if data.get("LogicalOperator") is not None:
        out["logical_operator"] = data["LogicalOperator"]
    return out
