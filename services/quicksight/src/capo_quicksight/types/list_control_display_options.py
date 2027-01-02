"""Generated from Smithy shape ``com.amazonaws.quicksight#ListControlDisplayOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.label_options
    import capo_quicksight.types.list_control_search_options
    import capo_quicksight.types.list_control_select_all_options
    import capo_quicksight.types.sheet_control_info_icon_label_options


class ListControlDisplayOptions(TypedDict, closed=True):
    search_options: NotRequired[
        "capo_quicksight.types.list_control_search_options.ListControlSearchOptions"
    ]
    """<p>The configuration of the search options in a list control.</p>"""
    select_all_options: NotRequired[
        "capo_quicksight.types.list_control_select_all_options.ListControlSelectAllOptions"
    ]
    """<p>The configuration of the <code>Select all</code> options in a list control.</p>"""
    title_options: NotRequired["capo_quicksight.types.label_options.LabelOptions"]
    """<p>The options to configure the title visibility, name, and font size.</p>"""
    info_icon_label_options: NotRequired[
        "capo_quicksight.types.sheet_control_info_icon_label_options.SheetControlInfoIconLabelOptions"
    ]
    """<p>The configuration of info icon label options.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListControlDisplayOptions) -> dict:
    out: dict = {}
    if "search_options" in value:
        import capo_quicksight.types.list_control_search_options

        out["SearchOptions"] = (
            capo_quicksight.types.list_control_search_options._serialize_json(
                value["search_options"]
            )
        )
    if "select_all_options" in value:
        import capo_quicksight.types.list_control_select_all_options

        out["SelectAllOptions"] = (
            capo_quicksight.types.list_control_select_all_options._serialize_json(
                value["select_all_options"]
            )
        )
    if "title_options" in value:
        import capo_quicksight.types.label_options

        out["TitleOptions"] = capo_quicksight.types.label_options._serialize_json(
            value["title_options"]
        )
    if "info_icon_label_options" in value:
        import capo_quicksight.types.sheet_control_info_icon_label_options

        out["InfoIconLabelOptions"] = (
            capo_quicksight.types.sheet_control_info_icon_label_options._serialize_json(
                value["info_icon_label_options"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ListControlDisplayOptions:
    out: ListControlDisplayOptions = {}  # type: ignore[typeddict-item]
    if data.get("SearchOptions") is not None:
        import capo_quicksight.types.list_control_search_options

        out["search_options"] = (
            capo_quicksight.types.list_control_search_options._deserialize_json(
                data["SearchOptions"]
            )
        )
    if data.get("SelectAllOptions") is not None:
        import capo_quicksight.types.list_control_select_all_options

        out["select_all_options"] = (
            capo_quicksight.types.list_control_select_all_options._deserialize_json(
                data["SelectAllOptions"]
            )
        )
    if data.get("TitleOptions") is not None:
        import capo_quicksight.types.label_options

        out["title_options"] = capo_quicksight.types.label_options._deserialize_json(
            data["TitleOptions"]
        )
    if data.get("InfoIconLabelOptions") is not None:
        import capo_quicksight.types.sheet_control_info_icon_label_options

        out["info_icon_label_options"] = (
            capo_quicksight.types.sheet_control_info_icon_label_options._deserialize_json(
                data["InfoIconLabelOptions"]
            )
        )
    return out
