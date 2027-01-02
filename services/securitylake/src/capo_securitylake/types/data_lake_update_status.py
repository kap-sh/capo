"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeUpdateStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_status
    import capo_securitylake.types.data_lake_update_exception


class DataLakeUpdateStatus(TypedDict, closed=True):
    request_id: NotRequired["str"]
    """<p>The unique ID for the last <code>UpdateDataLake</code> or <code>DeleteDataLake</code> API request.</p>"""
    status: NotRequired["capo_securitylake.types.data_lake_status.DataLakeStatus"]
    """<p>The status of the last <code>UpdateDataLake</code> or <code>DeleteDataLake</code> API request that was requested.</p>"""
    exception: NotRequired[
        "capo_securitylake.types.data_lake_update_exception.DataLakeUpdateException"
    ]
    """<p>The details of the last <code>UpdateDataLake</code>or <code>DeleteDataLake</code> API request which failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataLakeUpdateStatus:
    out: DataLakeUpdateStatus = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("status") is not None:
        import capo_securitylake.types.data_lake_status

        out["status"] = capo_securitylake.types.data_lake_status._deserialize_json(
            data["status"]
        )
    if data.get("exception") is not None:
        import capo_securitylake.types.data_lake_update_exception

        out["exception"] = (
            capo_securitylake.types.data_lake_update_exception._deserialize_json(
                data["exception"]
            )
        )
    return out
