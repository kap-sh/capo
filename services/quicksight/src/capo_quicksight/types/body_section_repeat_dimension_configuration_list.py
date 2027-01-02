"""Generated from Smithy shape ``com.amazonaws.quicksight#BodySectionRepeatDimensionConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.body_section_repeat_dimension_configuration

BodySectionRepeatDimensionConfigurationList: TypeAlias = list[
    "capo_quicksight.types.body_section_repeat_dimension_configuration.BodySectionRepeatDimensionConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BodySectionRepeatDimensionConfigurationList) -> list:
    import capo_quicksight.types.body_section_repeat_dimension_configuration

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.body_section_repeat_dimension_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> BodySectionRepeatDimensionConfigurationList:
    import capo_quicksight.types.body_section_repeat_dimension_configuration

    out: BodySectionRepeatDimensionConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.body_section_repeat_dimension_configuration._deserialize_json(
                item
            )
        )
    return out
