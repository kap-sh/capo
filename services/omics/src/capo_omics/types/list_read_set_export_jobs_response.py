"""Generated from Smithy shape ``com.amazonaws.omics#ListReadSetExportJobsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.export_read_set_job_detail_list
    import capo_omics.types.next_token


class ListReadSetExportJobsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_omics.types.next_token.NextToken"]
    """<p>A pagination token that's included if more results are available.</p>"""
    export_jobs: NotRequired[
        "capo_omics.types.export_read_set_job_detail_list.ExportReadSetJobDetailList"
    ]
    """<p>A list of jobs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReadSetExportJobsResponse:
    out: ListReadSetExportJobsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("exportJobs") is not None:
        import capo_omics.types.export_read_set_job_detail_list

        out["export_jobs"] = (
            capo_omics.types.export_read_set_job_detail_list._deserialize_json(
                data["exportJobs"]
            )
        )
    return out
