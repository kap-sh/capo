"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListCacheReportsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.marker


class ListCacheReportsInput(TypedDict, closed=True):
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>Opaque pagination token returned from a previous <code>ListCacheReports</code> operation. If present, <code>Marker</code> specifies where to continue the list from after a previous call to <code>ListCacheReports</code>. Optional.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListCacheReportsInput) -> dict:
    out: dict = {}
    if "marker" in value:
        out["Marker"] = value["marker"]
    return out
