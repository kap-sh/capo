"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultFilterListControlOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.control_sort_configuration_list
    import capo_quicksight.types.filter_selectable_values
    import capo_quicksight.types.list_control_display_options
    import capo_quicksight.types.sheet_control_list_type


class DefaultFilterListControlOptions(TypedDict, closed=True):
    display_options: NotRequired[
        "capo_quicksight.types.list_control_display_options.ListControlDisplayOptions"
    ]
    """<p>The display options of a control.</p>"""
    type: NotRequired[
        "capo_quicksight.types.sheet_control_list_type.SheetControlListType"
    ]
    """<p>The type of the <code>DefaultFilterListControlOptions</code>. Choose one of the following options:</p> <ul> <li> <p> <code>MULTI_SELECT</code>: The user can select multiple entries from the list.</p> </li> <li> <p> <code>SINGLE_SELECT</code>: The user can select a single entry from the list.</p> </li> </ul>"""
    selectable_values: NotRequired[
        "capo_quicksight.types.filter_selectable_values.FilterSelectableValues"
    ]
    """<p>A list of selectable values that are used in a control.</p>"""
    control_sort_configurations: NotRequired[
        "capo_quicksight.types.control_sort_configuration_list.ControlSortConfigurationList"
    ]
    """<p>The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultFilterListControlOptions) -> dict:
    out: dict = {}
    if "display_options" in value:
        import capo_quicksight.types.list_control_display_options

        out["DisplayOptions"] = (
            capo_quicksight.types.list_control_display_options._serialize_json(
                value["display_options"]
            )
        )
    if "type" in value:
        import capo_quicksight.types.sheet_control_list_type

        out["Type"] = capo_quicksight.types.sheet_control_list_type._serialize_json(
            value["type"]
        )
    if "selectable_values" in value:
        import capo_quicksight.types.filter_selectable_values

        out["SelectableValues"] = (
            capo_quicksight.types.filter_selectable_values._serialize_json(
                value["selectable_values"]
            )
        )
    if "control_sort_configurations" in value:
        import capo_quicksight.types.control_sort_configuration_list

        out["ControlSortConfigurations"] = (
            capo_quicksight.types.control_sort_configuration_list._serialize_json(
                value["control_sort_configurations"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DefaultFilterListControlOptions:
    out: DefaultFilterListControlOptions = {}  # type: ignore[typeddict-item]
    if data.get("DisplayOptions") is not None:
        import capo_quicksight.types.list_control_display_options

        out["display_options"] = (
            capo_quicksight.types.list_control_display_options._deserialize_json(
                data["DisplayOptions"]
            )
        )
    if data.get("Type") is not None:
        import capo_quicksight.types.sheet_control_list_type

        out["type"] = capo_quicksight.types.sheet_control_list_type._deserialize_json(
            data["Type"]
        )
    if data.get("SelectableValues") is not None:
        import capo_quicksight.types.filter_selectable_values

        out["selectable_values"] = (
            capo_quicksight.types.filter_selectable_values._deserialize_json(
                data["SelectableValues"]
            )
        )
    if data.get("ControlSortConfigurations") is not None:
        import capo_quicksight.types.control_sort_configuration_list

        out["control_sort_configurations"] = (
            capo_quicksight.types.control_sort_configuration_list._deserialize_json(
                data["ControlSortConfigurations"]
            )
        )
    return out
