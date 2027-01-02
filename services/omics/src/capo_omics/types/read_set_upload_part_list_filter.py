"""Generated from Smithy shape ``com.amazonaws.omics#ReadSetUploadPartListFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class ReadSetUploadPartListFilter(TypedDict, closed=True):
    created_after: NotRequired["datetime.datetime"]
    """<p> Filters for read set uploads after a specified time. </p>"""
    created_before: NotRequired["datetime.datetime"]
    """<p> Filters for read set part uploads before a specified time. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReadSetUploadPartListFilter) -> dict:
    out: dict = {}
    if "created_after" in value:
        import capo_omics._protocol.serialize

        out["createdAfter"] = capo_omics._protocol.serialize.fmt_date_time(
            value["created_after"]
        )
    if "created_before" in value:
        import capo_omics._protocol.serialize

        out["createdBefore"] = capo_omics._protocol.serialize.fmt_date_time(
            value["created_before"]
        )
    return out
