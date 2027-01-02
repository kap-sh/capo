"""Generated from Smithy shape ``com.amazonaws.quicksight#DateTimeParameter``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.sensitive_timestamp_list


class DateTimeParameter(TypedDict, closed=True):
    name: "capo_quicksight.types.non_empty_string.NonEmptyString"
    """<p>A display name for the date-time parameter.</p>"""
    values: "capo_quicksight.types.sensitive_timestamp_list.SensitiveTimestampList"
    """<p>The values for the date-time parameter.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DateTimeParameter) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_quicksight.types.sensitive_timestamp_list

    out["Values"] = capo_quicksight.types.sensitive_timestamp_list._serialize_json(
        value["values"]
    )
    return out


def _deserialize_json(data: dict) -> DateTimeParameter:
    out: DateTimeParameter = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Values") is not None:
        import capo_quicksight.types.sensitive_timestamp_list

        out["values"] = (
            capo_quicksight.types.sensitive_timestamp_list._deserialize_json(
                data["Values"]
            )
        )
    else:
        out["values"] = []
    return out


def _redact_sensitive(value: DateTimeParameter) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "values" in value:
        import capo_quicksight.types.sensitive_timestamp_list

        out["values"] = (
            capo_quicksight.types.sensitive_timestamp_list._redact_sensitive(
                value["values"]
            )
        )
    return out
