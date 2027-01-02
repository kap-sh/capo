"""Generated from Smithy shape ``com.amazonaws.mgn#DescribeJobsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.describe_jobs_request_filters_job_i_ds
    import capo_mgn.types.iso8601_datetime_string


class DescribeJobsRequestFilters(TypedDict, closed=True):
    job_i_ds: NotRequired[
        "capo_mgn.types.describe_jobs_request_filters_job_i_ds.DescribeJobsRequestFiltersJobIDs"
    ]
    """<p>Request to describe Job log filters by job ID.</p>"""
    from_date: NotRequired[
        "capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Request to describe Job log filters by date.</p>"""
    to_date: NotRequired["capo_mgn.types.iso8601_datetime_string.ISO8601DatetimeString"]
    """<p>Request to describe job log items by last date.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeJobsRequestFilters) -> dict:
    out: dict = {}
    if "job_i_ds" in value:
        import capo_mgn.types.describe_jobs_request_filters_job_i_ds

        out["jobIDs"] = (
            capo_mgn.types.describe_jobs_request_filters_job_i_ds._serialize_json(
                value["job_i_ds"]
            )
        )
    if "from_date" in value:
        out["fromDate"] = value["from_date"]
    if "to_date" in value:
        out["toDate"] = value["to_date"]
    return out
