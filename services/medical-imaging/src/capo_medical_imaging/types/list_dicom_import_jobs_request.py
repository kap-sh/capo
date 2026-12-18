"""Generated from Smithy shape ``com.amazonaws.medicalimaging#ListDICOMImportJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medical_imaging.types.datastore_id
    import capo_medical_imaging.types.job_status
    import capo_medical_imaging.types.next_token


class ListDICOMImportJobsRequest(TypedDict, closed=True):
    datastore_id: "capo_medical_imaging.types.datastore_id.DatastoreId"
    """<p>The data store identifier.</p>"""
    job_status: NotRequired["capo_medical_imaging.types.job_status.JobStatus"]
    """<p>The filters for listing import jobs based on status.</p>"""
    next_token: NotRequired["capo_medical_imaging.types.next_token.NextToken"]
    """<p>The pagination token used to request the list of import jobs on the next page.</p>"""
    max_results: NotRequired["int"]
    """<p>The max results count. The upper bound is determined by load testing.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDICOMImportJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDICOMImportJobsRequest:
    out: ListDICOMImportJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("datastoreId") is not None:
        out["datastore_id"] = data["datastoreId"]
    else:
        out["datastore_id"] = ""
    if data.get("jobStatus") is not None:
        import capo_medical_imaging.types.job_status

        out["job_status"] = capo_medical_imaging.types.job_status.deserialize_json(
            data["jobStatus"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
