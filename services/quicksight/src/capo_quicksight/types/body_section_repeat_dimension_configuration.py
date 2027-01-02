"""Generated from Smithy shape ``com.amazonaws.quicksight#BodySectionRepeatDimensionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.body_section_dynamic_category_dimension_configuration
    import capo_quicksight.types.body_section_dynamic_numeric_dimension_configuration


class BodySectionRepeatDimensionConfiguration(TypedDict, closed=True):
    dynamic_category_dimension_configuration: NotRequired[
        "capo_quicksight.types.body_section_dynamic_category_dimension_configuration.BodySectionDynamicCategoryDimensionConfiguration"
    ]
    """<p>Describes the <b>Category</b> dataset column and constraints around the dynamic values that will be used in repeating the section contents.</p>"""
    dynamic_numeric_dimension_configuration: NotRequired[
        "capo_quicksight.types.body_section_dynamic_numeric_dimension_configuration.BodySectionDynamicNumericDimensionConfiguration"
    ]
    """<p>Describes the <b>Numeric</b> dataset column and constraints around the dynamic values used to repeat the contents of a section.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BodySectionRepeatDimensionConfiguration) -> dict:
    out: dict = {}
    if "dynamic_category_dimension_configuration" in value:
        import capo_quicksight.types.body_section_dynamic_category_dimension_configuration

        out["DynamicCategoryDimensionConfiguration"] = (
            capo_quicksight.types.body_section_dynamic_category_dimension_configuration._serialize_json(
                value["dynamic_category_dimension_configuration"]
            )
        )
    if "dynamic_numeric_dimension_configuration" in value:
        import capo_quicksight.types.body_section_dynamic_numeric_dimension_configuration

        out["DynamicNumericDimensionConfiguration"] = (
            capo_quicksight.types.body_section_dynamic_numeric_dimension_configuration._serialize_json(
                value["dynamic_numeric_dimension_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BodySectionRepeatDimensionConfiguration:
    out: BodySectionRepeatDimensionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DynamicCategoryDimensionConfiguration") is not None:
        import capo_quicksight.types.body_section_dynamic_category_dimension_configuration

        out["dynamic_category_dimension_configuration"] = (
            capo_quicksight.types.body_section_dynamic_category_dimension_configuration._deserialize_json(
                data["DynamicCategoryDimensionConfiguration"]
            )
        )
    if data.get("DynamicNumericDimensionConfiguration") is not None:
        import capo_quicksight.types.body_section_dynamic_numeric_dimension_configuration

        out["dynamic_numeric_dimension_configuration"] = (
            capo_quicksight.types.body_section_dynamic_numeric_dimension_configuration._deserialize_json(
                data["DynamicNumericDimensionConfiguration"]
            )
        )
    return out
