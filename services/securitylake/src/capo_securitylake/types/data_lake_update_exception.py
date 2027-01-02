"""Generated from Smithy shape ``com.amazonaws.securitylake#DataLakeUpdateException``."""

from typing_extensions import NotRequired, TypedDict


class DataLakeUpdateException(TypedDict, closed=True):
    reason: NotRequired["str"]
    """<p>The reason for the exception of the last <code>UpdateDataLake</code>or <code>DeleteDataLake</code> API request.</p>"""
    code: NotRequired["str"]
    """<p>The reason code for the exception of the last <code>UpdateDataLake</code> or <code>DeleteDataLake</code> API request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataLakeUpdateException:
    out: DataLakeUpdateException = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    return out
