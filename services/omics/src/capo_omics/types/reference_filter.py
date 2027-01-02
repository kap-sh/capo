"""Generated from Smithy shape ``com.amazonaws.omics#ReferenceFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_omics.types.md5
    import capo_omics.types.reference_name


class ReferenceFilter(TypedDict, closed=True):
    name: NotRequired["capo_omics.types.reference_name.ReferenceName"]
    """<p>A name to filter on.</p>"""
    md5: NotRequired["capo_omics.types.md5.Md5"]
    """<p>An MD5 checksum to filter on.</p>"""
    created_after: NotRequired["datetime.datetime"]
    """<p>The filter's start date.</p>"""
    created_before: NotRequired["datetime.datetime"]
    """<p>The filter's end date.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReferenceFilter) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "md5" in value:
        out["md5"] = value["md5"]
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
