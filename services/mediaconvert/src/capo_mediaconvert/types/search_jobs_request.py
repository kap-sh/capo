"""Generated from Smithy shape ``com.amazonaws.mediaconvert#SearchJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__integer_min1_max20
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.job_status
    import capo_mediaconvert.types.order


class SearchJobsRequest(TypedDict, closed=True):
    input_file: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Optional. Provide your input file URL or your partial input file name. The maximum length for an input file is 300 characters."""
    max_results: NotRequired[
        "capo_mediaconvert.types.__integer_min1_max20.__integerMin1Max20"
    ]
    """Optional. Number of jobs, up to twenty, that will be returned at one time."""
    next_token: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Optional. Use this string, provided with the response to a previous request, to request the next batch of jobs."""
    order: NotRequired["capo_mediaconvert.types.order.Order"]
    """Optional. When you request lists of resources, you can specify whether they are sorted in ASCENDING or DESCENDING order. Default varies by resource."""
    queue: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Optional. Provide a queue name, or a queue ARN, to return only jobs from that queue."""
    status: NotRequired["capo_mediaconvert.types.job_status.JobStatus"]
    """Optional. A job's status can be SUBMITTED, PROGRESSING, COMPLETE, CANCELED, or ERROR."""


# --- restJson1 ser/de ---
def serialize_json(value: SearchJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> SearchJobsRequest:
    out: SearchJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("InputFile") is not None:
        out["input_file"] = data["InputFile"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Order") is not None:
        import capo_mediaconvert.types.order

        out["order"] = capo_mediaconvert.types.order.deserialize_json(data["Order"])
    if data.get("Queue") is not None:
        out["queue"] = data["Queue"]
    if data.get("Status") is not None:
        import capo_mediaconvert.types.job_status

        out["status"] = capo_mediaconvert.types.job_status.deserialize_json(
            data["Status"]
        )
    return out
