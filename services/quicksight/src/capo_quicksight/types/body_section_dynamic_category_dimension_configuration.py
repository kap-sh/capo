"""Generated from Smithy shape ``com.amazonaws.quicksight#BodySectionDynamicCategoryDimensionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.body_section_dynamic_dimension_limit
    import capo_quicksight.types.body_section_dynamic_dimension_sort_configuration_list
    import capo_quicksight.types.column_identifier


class BodySectionDynamicCategoryDimensionConfiguration(TypedDict, closed=True):
    column: "capo_quicksight.types.column_identifier.ColumnIdentifier"
    limit: NotRequired[
        "capo_quicksight.types.body_section_dynamic_dimension_limit.BodySectionDynamicDimensionLimit"
    ]
    """<p>Number of values to use from the column for repetition.</p>"""
    sort_by_metrics: NotRequired[
        "capo_quicksight.types.body_section_dynamic_dimension_sort_configuration_list.BodySectionDynamicDimensionSortConfigurationList"
    ]
    """<p>Sort criteria on the column values that you use for repetition. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BodySectionDynamicCategoryDimensionConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.column_identifier

    out["Column"] = capo_quicksight.types.column_identifier._serialize_json(
        value["column"]
    )
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "sort_by_metrics" in value:
        import capo_quicksight.types.body_section_dynamic_dimension_sort_configuration_list

        out["SortByMetrics"] = (
            capo_quicksight.types.body_section_dynamic_dimension_sort_configuration_list._serialize_json(
                value["sort_by_metrics"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BodySectionDynamicCategoryDimensionConfiguration:
    out: BodySectionDynamicCategoryDimensionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Column") is not None:
        import capo_quicksight.types.column_identifier

        out["column"] = capo_quicksight.types.column_identifier._deserialize_json(
            data["Column"]
        )
    else:
        raise DeserializationError(
            "BodySectionDynamicCategoryDimensionConfiguration.column required"
        )
    if data.get("Limit") is not None:
        out["limit"] = data["Limit"]
    if data.get("SortByMetrics") is not None:
        import capo_quicksight.types.body_section_dynamic_dimension_sort_configuration_list

        out["sort_by_metrics"] = (
            capo_quicksight.types.body_section_dynamic_dimension_sort_configuration_list._deserialize_json(
                data["SortByMetrics"]
            )
        )
    return out
