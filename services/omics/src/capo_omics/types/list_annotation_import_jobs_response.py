"""Generated from Smithy shape ``com.amazonaws.omics#ListAnnotationImportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.annotation_import_job_items


class ListAnnotationImportJobsResponse(TypedDict, closed=True):
    annotation_import_jobs: NotRequired[
        "capo_omics.types.annotation_import_job_items.AnnotationImportJobItems"
    ]
    """<p>A list of jobs.</p>"""
    next_token: NotRequired["str"]
    """<p>Specifies the pagination token from a previous request to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAnnotationImportJobsResponse:
    out: ListAnnotationImportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("annotationImportJobs") is not None:
        import capo_omics.types.annotation_import_job_items

        out["annotation_import_jobs"] = (
            capo_omics.types.annotation_import_job_items._deserialize_json(
                data["annotationImportJobs"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
