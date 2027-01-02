"""Generated from Smithy shape ``com.amazonaws.omics#ListAnnotationImportJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.id_list
    import capo_omics.types.list_annotation_import_jobs_filter


class ListAnnotationImportJobsRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of jobs to return in one page of results.</p>"""
    ids: NotRequired["capo_omics.types.id_list.IdList"]
    """<p>IDs of annotation import jobs to retrieve.</p>"""
    next_token: NotRequired["str"]
    """<p>Specifies the pagination token from a previous request to retrieve the next page of results.</p>"""
    filter: NotRequired[
        "capo_omics.types.list_annotation_import_jobs_filter.ListAnnotationImportJobsFilter"
    ]
    """<p>A filter to apply to the list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListAnnotationImportJobsRequest) -> dict:
    out: dict = {}
    if "ids" in value:
        import capo_omics.types.id_list

        out["ids"] = capo_omics.types.id_list._serialize_json(value["ids"])
    if "filter" in value:
        import capo_omics.types.list_annotation_import_jobs_filter

        out["filter"] = (
            capo_omics.types.list_annotation_import_jobs_filter._serialize_json(
                value["filter"]
            )
        )
    return out
