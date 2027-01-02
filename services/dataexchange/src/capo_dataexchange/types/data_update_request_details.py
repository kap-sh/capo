"""Generated from Smithy shape ``com.amazonaws.dataexchange#DataUpdateRequestDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.timestamp


class DataUpdateRequestDetails(TypedDict, closed=True):
    data_updated_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>A datetime in the past when the data was updated. This typically means that the underlying resource supporting the data set was updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataUpdateRequestDetails) -> dict:
    out: dict = {}
    if "data_updated_at" in value:
        import capo_dataexchange.types.timestamp

        out["DataUpdatedAt"] = capo_dataexchange.types.timestamp._serialize_json(
            value["data_updated_at"]
        )
    return out
