"""Generated from Smithy shape ``com.amazonaws.quicksight#DateTimeFormatConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.date_time_format
    import capo_quicksight.types.null_value_format_configuration
    import capo_quicksight.types.numeric_format_configuration


class DateTimeFormatConfiguration(TypedDict, closed=True):
    date_time_format: NotRequired[
        "capo_quicksight.types.date_time_format.DateTimeFormat"
    ]
    """<p>Determines the <code>DateTime</code> format.</p>"""
    null_value_format_configuration: NotRequired[
        "capo_quicksight.types.null_value_format_configuration.NullValueFormatConfiguration"
    ]
    """<p>The options that determine the null value format configuration.</p>"""
    numeric_format_configuration: NotRequired[
        "capo_quicksight.types.numeric_format_configuration.NumericFormatConfiguration"
    ]
    """<p>The formatting configuration for numeric <code>DateTime</code> fields.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DateTimeFormatConfiguration) -> dict:
    out: dict = {}
    if "date_time_format" in value:
        out["DateTimeFormat"] = value["date_time_format"]
    if "null_value_format_configuration" in value:
        import capo_quicksight.types.null_value_format_configuration

        out["NullValueFormatConfiguration"] = (
            capo_quicksight.types.null_value_format_configuration._serialize_json(
                value["null_value_format_configuration"]
            )
        )
    if "numeric_format_configuration" in value:
        import capo_quicksight.types.numeric_format_configuration

        out["NumericFormatConfiguration"] = (
            capo_quicksight.types.numeric_format_configuration._serialize_json(
                value["numeric_format_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> DateTimeFormatConfiguration:
    out: DateTimeFormatConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DateTimeFormat") is not None:
        out["date_time_format"] = data["DateTimeFormat"]
    if data.get("NullValueFormatConfiguration") is not None:
        import capo_quicksight.types.null_value_format_configuration

        out["null_value_format_configuration"] = (
            capo_quicksight.types.null_value_format_configuration._deserialize_json(
                data["NullValueFormatConfiguration"]
            )
        )
    if data.get("NumericFormatConfiguration") is not None:
        import capo_quicksight.types.numeric_format_configuration

        out["numeric_format_configuration"] = (
            capo_quicksight.types.numeric_format_configuration._deserialize_json(
                data["NumericFormatConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: DateTimeFormatConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "null_value_format_configuration" in value:
        import capo_quicksight.types.null_value_format_configuration

        out["null_value_format_configuration"] = (
            capo_quicksight.types.null_value_format_configuration._redact_sensitive(
                value["null_value_format_configuration"]
            )
        )
    if "numeric_format_configuration" in value:
        import capo_quicksight.types.numeric_format_configuration

        out["numeric_format_configuration"] = (
            capo_quicksight.types.numeric_format_configuration._redact_sensitive(
                value["numeric_format_configuration"]
            )
        )
    return out
