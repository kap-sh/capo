"""Generated from Smithy shape ``com.amazonaws.quicksight#DefaultHierarchyFilterDropDownControlOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.commit_mode
    import capo_quicksight.types.control_sort_configuration_list
    import capo_quicksight.types.control_title_format_text
    import capo_quicksight.types.hierarchy_filter_drop_down_control_display_options
    import capo_quicksight.types.sheet_control_list_type


class DefaultHierarchyFilterDropDownControlOptions(TypedDict, closed=True):
    display_options: NotRequired[
        "capo_quicksight.types.hierarchy_filter_drop_down_control_display_options.HierarchyFilterDropDownControlDisplayOptions"
    ]
    """<p>The display options of a control.</p>"""
    type: NotRequired[
        "capo_quicksight.types.sheet_control_list_type.SheetControlListType"
    ]
    """<p>The type of the <code>DefaultHierarchyFilterDropDownControlOptions</code>. Choose one of the following options:</p> <ul> <li> <p> <code>MULTI_SELECT</code>: The user can select multiple entries from a dropdown menu.</p> </li> <li> <p> <code>SINGLE_SELECT</code>: The user can select a single entry from a dropdown menu.</p> </li> </ul>"""
    commit_mode: NotRequired["capo_quicksight.types.commit_mode.CommitMode"]
    """<p>The visibility configuration of the Apply button on a <code>HierarchyFilterDropDownControl</code>.</p>"""
    control_sort_configurations: NotRequired[
        "capo_quicksight.types.control_sort_configuration_list.ControlSortConfigurationList"
    ]
    """<p>The sort configuration for the values displayed in the control. Only one sort configuration can be applied per control.</p>"""
    control_title_format_text: NotRequired[
        "capo_quicksight.types.control_title_format_text.ControlTitleFormatText"
    ]
    """<p>The title text format configuration for the control.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultHierarchyFilterDropDownControlOptions) -> dict:
    out: dict = {}
    if "display_options" in value:
        import capo_quicksight.types.hierarchy_filter_drop_down_control_display_options

        out["DisplayOptions"] = (
            capo_quicksight.types.hierarchy_filter_drop_down_control_display_options._serialize_json(
                value["display_options"]
            )
        )
    if "type" in value:
        import capo_quicksight.types.sheet_control_list_type

        out["Type"] = capo_quicksight.types.sheet_control_list_type._serialize_json(
            value["type"]
        )
    if "commit_mode" in value:
        import capo_quicksight.types.commit_mode

        out["CommitMode"] = capo_quicksight.types.commit_mode._serialize_json(
            value["commit_mode"]
        )
    if "control_sort_configurations" in value:
        import capo_quicksight.types.control_sort_configuration_list

        out["ControlSortConfigurations"] = (
            capo_quicksight.types.control_sort_configuration_list._serialize_json(
                value["control_sort_configurations"]
            )
        )
    if "control_title_format_text" in value:
        import capo_quicksight.types.control_title_format_text

        out["ControlTitleFormatText"] = (
            capo_quicksight.types.control_title_format_text._serialize_json(
                value["control_title_format_text"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DefaultHierarchyFilterDropDownControlOptions:
    out: DefaultHierarchyFilterDropDownControlOptions = {}  # type: ignore[typeddict-item]
    if data.get("DisplayOptions") is not None:
        import capo_quicksight.types.hierarchy_filter_drop_down_control_display_options

        out["display_options"] = (
            capo_quicksight.types.hierarchy_filter_drop_down_control_display_options._deserialize_json(
                data["DisplayOptions"]
            )
        )
    if data.get("Type") is not None:
        import capo_quicksight.types.sheet_control_list_type

        out["type"] = capo_quicksight.types.sheet_control_list_type._deserialize_json(
            data["Type"]
        )
    if data.get("CommitMode") is not None:
        import capo_quicksight.types.commit_mode

        out["commit_mode"] = capo_quicksight.types.commit_mode._deserialize_json(
            data["CommitMode"]
        )
    if data.get("ControlSortConfigurations") is not None:
        import capo_quicksight.types.control_sort_configuration_list

        out["control_sort_configurations"] = (
            capo_quicksight.types.control_sort_configuration_list._deserialize_json(
                data["ControlSortConfigurations"]
            )
        )
    if data.get("ControlTitleFormatText") is not None:
        import capo_quicksight.types.control_title_format_text

        out["control_title_format_text"] = (
            capo_quicksight.types.control_title_format_text._deserialize_json(
                data["ControlTitleFormatText"]
            )
        )
    return out
