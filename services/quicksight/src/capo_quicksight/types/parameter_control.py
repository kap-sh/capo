"""Generated from Smithy shape ``com.amazonaws.quicksight#ParameterControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.parameter_date_time_picker_control
    import capo_quicksight.types.parameter_drop_down_control
    import capo_quicksight.types.parameter_list_control
    import capo_quicksight.types.parameter_slider_control
    import capo_quicksight.types.parameter_text_area_control
    import capo_quicksight.types.parameter_text_field_control


class ParameterControl(TypedDict, closed=True):
    date_time_picker: NotRequired[
        "capo_quicksight.types.parameter_date_time_picker_control.ParameterDateTimePickerControl"
    ]
    """<p>A control from a date parameter that specifies date and time.</p>"""
    list: NotRequired[
        "capo_quicksight.types.parameter_list_control.ParameterListControl"
    ]
    """<p>A control to display a list with buttons or boxes that are used to select either a single value or multiple values.</p>"""
    dropdown: NotRequired[
        "capo_quicksight.types.parameter_drop_down_control.ParameterDropDownControl"
    ]
    """<p>A control to display a dropdown list with buttons that are used to select a single value.</p>"""
    text_field: NotRequired[
        "capo_quicksight.types.parameter_text_field_control.ParameterTextFieldControl"
    ]
    """<p>A control to display a text box that is used to enter a single entry.</p>"""
    text_area: NotRequired[
        "capo_quicksight.types.parameter_text_area_control.ParameterTextAreaControl"
    ]
    """<p>A control to display a text box that is used to enter multiple entries.</p>"""
    slider: NotRequired[
        "capo_quicksight.types.parameter_slider_control.ParameterSliderControl"
    ]
    """<p>A control to display a horizontal toggle bar. This is used to change a value by sliding the toggle.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ParameterControl) -> dict:
    out: dict = {}
    if "date_time_picker" in value:
        import capo_quicksight.types.parameter_date_time_picker_control

        out["DateTimePicker"] = (
            capo_quicksight.types.parameter_date_time_picker_control._serialize_json(
                value["date_time_picker"]
            )
        )
    if "list" in value:
        import capo_quicksight.types.parameter_list_control

        out["List"] = capo_quicksight.types.parameter_list_control._serialize_json(
            value["list"]
        )
    if "dropdown" in value:
        import capo_quicksight.types.parameter_drop_down_control

        out["Dropdown"] = (
            capo_quicksight.types.parameter_drop_down_control._serialize_json(
                value["dropdown"]
            )
        )
    if "text_field" in value:
        import capo_quicksight.types.parameter_text_field_control

        out["TextField"] = (
            capo_quicksight.types.parameter_text_field_control._serialize_json(
                value["text_field"]
            )
        )
    if "text_area" in value:
        import capo_quicksight.types.parameter_text_area_control

        out["TextArea"] = (
            capo_quicksight.types.parameter_text_area_control._serialize_json(
                value["text_area"]
            )
        )
    if "slider" in value:
        import capo_quicksight.types.parameter_slider_control

        out["Slider"] = capo_quicksight.types.parameter_slider_control._serialize_json(
            value["slider"]
        )
    return out


def _deserialize_json(data: dict) -> ParameterControl:
    out: ParameterControl = {}  # type: ignore[typeddict-item]
    if data.get("DateTimePicker") is not None:
        import capo_quicksight.types.parameter_date_time_picker_control

        out["date_time_picker"] = (
            capo_quicksight.types.parameter_date_time_picker_control._deserialize_json(
                data["DateTimePicker"]
            )
        )
    if data.get("List") is not None:
        import capo_quicksight.types.parameter_list_control

        out["list"] = capo_quicksight.types.parameter_list_control._deserialize_json(
            data["List"]
        )
    if data.get("Dropdown") is not None:
        import capo_quicksight.types.parameter_drop_down_control

        out["dropdown"] = (
            capo_quicksight.types.parameter_drop_down_control._deserialize_json(
                data["Dropdown"]
            )
        )
    if data.get("TextField") is not None:
        import capo_quicksight.types.parameter_text_field_control

        out["text_field"] = (
            capo_quicksight.types.parameter_text_field_control._deserialize_json(
                data["TextField"]
            )
        )
    if data.get("TextArea") is not None:
        import capo_quicksight.types.parameter_text_area_control

        out["text_area"] = (
            capo_quicksight.types.parameter_text_area_control._deserialize_json(
                data["TextArea"]
            )
        )
    if data.get("Slider") is not None:
        import capo_quicksight.types.parameter_slider_control

        out["slider"] = (
            capo_quicksight.types.parameter_slider_control._deserialize_json(
                data["Slider"]
            )
        )
    return out
