"""Generated from Smithy shape ``com.amazonaws.quicksight#CategoryInnerFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.category_filter_configuration
    import capo_quicksight.types.column_identifier
    import capo_quicksight.types.default_filter_control_configuration


class CategoryInnerFilter(TypedDict, closed=True):
    column: "capo_quicksight.types.column_identifier.ColumnIdentifier"
    configuration: "capo_quicksight.types.category_filter_configuration.CategoryFilterConfiguration"
    default_filter_control_configuration: NotRequired[
        "capo_quicksight.types.default_filter_control_configuration.DefaultFilterControlConfiguration"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: CategoryInnerFilter) -> dict:
    out: dict = {}
    import capo_quicksight.types.column_identifier

    out["Column"] = capo_quicksight.types.column_identifier._serialize_json(
        value["column"]
    )
    import capo_quicksight.types.category_filter_configuration

    out["Configuration"] = (
        capo_quicksight.types.category_filter_configuration._serialize_json(
            value["configuration"]
        )
    )
    if "default_filter_control_configuration" in value:
        import capo_quicksight.types.default_filter_control_configuration

        out["DefaultFilterControlConfiguration"] = (
            capo_quicksight.types.default_filter_control_configuration._serialize_json(
                value["default_filter_control_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CategoryInnerFilter:
    out: CategoryInnerFilter = {}  # type: ignore[typeddict-item]
    if data.get("Column") is not None:
        import capo_quicksight.types.column_identifier

        out["column"] = capo_quicksight.types.column_identifier._deserialize_json(
            data["Column"]
        )
    else:
        raise DeserializationError("CategoryInnerFilter.column required")
    if data.get("Configuration") is not None:
        import capo_quicksight.types.category_filter_configuration

        out["configuration"] = (
            capo_quicksight.types.category_filter_configuration._deserialize_json(
                data["Configuration"]
            )
        )
    else:
        raise DeserializationError("CategoryInnerFilter.configuration required")
    if data.get("DefaultFilterControlConfiguration") is not None:
        import capo_quicksight.types.default_filter_control_configuration

        out["default_filter_control_configuration"] = (
            capo_quicksight.types.default_filter_control_configuration._deserialize_json(
                data["DefaultFilterControlConfiguration"]
            )
        )
    return out
