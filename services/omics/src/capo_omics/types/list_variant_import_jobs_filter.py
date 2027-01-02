"""Generated from Smithy shape ``com.amazonaws.omics#ListVariantImportJobsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.job_status


class ListVariantImportJobsFilter(TypedDict, closed=True):
    status: NotRequired["capo_omics.types.job_status.JobStatus"]
    """<p>A status to filter on.</p>"""
    store_name: NotRequired["str"]
    """<p>A store name to filter on.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListVariantImportJobsFilter) -> dict:
    out: dict = {}
    if "status" in value:
        out["status"] = value["status"]
    if "store_name" in value:
        out["storeName"] = value["store_name"]
    return out
