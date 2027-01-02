"""Generated from Smithy shape ``com.amazonaws.quicksight#LineSeriesAxisDisplayOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.axis_display_options
    import capo_quicksight.types.missing_data_configuration_list


class LineSeriesAxisDisplayOptions(TypedDict, closed=True):
    axis_options: NotRequired[
        "capo_quicksight.types.axis_display_options.AxisDisplayOptions"
    ]
    """<p>The options that determine the presentation of the line series axis.</p>"""
    missing_data_configurations: NotRequired[
        "capo_quicksight.types.missing_data_configuration_list.MissingDataConfigurationList"
    ]
    """<p>The configuration options that determine how missing data is treated during the rendering of a line chart.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LineSeriesAxisDisplayOptions) -> dict:
    out: dict = {}
    if "axis_options" in value:
        import capo_quicksight.types.axis_display_options

        out["AxisOptions"] = capo_quicksight.types.axis_display_options._serialize_json(
            value["axis_options"]
        )
    if "missing_data_configurations" in value:
        import capo_quicksight.types.missing_data_configuration_list

        out["MissingDataConfigurations"] = (
            capo_quicksight.types.missing_data_configuration_list._serialize_json(
                value["missing_data_configurations"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LineSeriesAxisDisplayOptions:
    out: LineSeriesAxisDisplayOptions = {}  # type: ignore[typeddict-item]
    if data.get("AxisOptions") is not None:
        import capo_quicksight.types.axis_display_options

        out["axis_options"] = (
            capo_quicksight.types.axis_display_options._deserialize_json(
                data["AxisOptions"]
            )
        )
    if data.get("MissingDataConfigurations") is not None:
        import capo_quicksight.types.missing_data_configuration_list

        out["missing_data_configurations"] = (
            capo_quicksight.types.missing_data_configuration_list._deserialize_json(
                data["MissingDataConfigurations"]
            )
        )
    return out
