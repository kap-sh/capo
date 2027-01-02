"""Generated from Smithy shape ``com.amazonaws.mgn#ImportTaskError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.import_error_data
    import capo_mgn.types.import_error_type
    import capo_mgn.types.iso8601_datetime_string


class ImportTaskError(TypedDict, closed=True):
    error_date_time: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Import task error datetime.</p>"""
    error_type: NotRequired["capo_mgn.types.import_error_type.ImportErrorType"]
    """<p>Import task error type.</p>"""
    error_data: NotRequired["capo_mgn.types.import_error_data.ImportErrorData"]
    """<p>Import task error data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportTaskError:
    out: ImportTaskError = {}  # type: ignore[typeddict-item]
    if data.get("errorDateTime") is not None:
        out["error_date_time"] = data["errorDateTime"]
    if data.get("errorType") is not None:
        out["error_type"] = data["errorType"]
    if data.get("errorData") is not None:
        import capo_mgn.types.import_error_data

        out["error_data"] = capo_mgn.types.import_error_data._deserialize_json(
            data["errorData"]
        )
    return out
