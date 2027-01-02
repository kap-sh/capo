"""Generated from Smithy shape ``com.amazonaws.quicksight#DataSourceErrorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.data_source_error_info_type
    import capo_quicksight.types.string


class DataSourceErrorInfo(TypedDict, closed=True):
    type: NotRequired[
        "capo_quicksight.types.data_source_error_info_type.DataSourceErrorInfoType"
    ]
    """<p>Error type.</p>"""
    message: NotRequired["capo_quicksight.types.string.String"]
    """<p>Error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataSourceErrorInfo:
    out: DataSourceErrorInfo = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.data_source_error_info_type

        out["type"] = (
            capo_quicksight.types.data_source_error_info_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
