"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IdentityResolutionJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.exporting_location
    import capo_customer_profiles.types.identity_resolution_job_status
    import capo_customer_profiles.types.job_stats
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.string_to2048
    import capo_customer_profiles.types.timestamp
    import capo_customer_profiles.types.uuid


class IdentityResolutionJob(TypedDict, closed=True):
    domain_name: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>The unique name of the domain.</p>"""
    job_id: NotRequired["capo_customer_profiles.types.uuid.uuid"]
    """<p>The unique identifier of the Identity Resolution Job.</p>"""
    status: NotRequired[
        "capo_customer_profiles.types.identity_resolution_job_status.IdentityResolutionJobStatus"
    ]
    """<p>The status of the Identity Resolution Job.</p> <ul> <li> <p> <code>PENDING</code>: The Identity Resolution Job is scheduled but has not started yet. If you turn off the Identity Resolution feature in your domain, jobs in the <code>PENDING</code> state are deleted.</p> </li> <li> <p> <code>PREPROCESSING</code>: The Identity Resolution Job is loading your data.</p> </li> <li> <p> <code>FIND_MATCHING</code>: The Identity Resolution Job is using the machine learning model to identify profiles that belong to the same matching group.</p> </li> <li> <p> <code>MERGING</code>: The Identity Resolution Job is merging duplicate profiles.</p> </li> <li> <p> <code>COMPLETED</code>: The Identity Resolution Job completed successfully.</p> </li> <li> <p> <code>PARTIAL_SUCCESS</code>: There's a system error and not all of the data is merged. The Identity Resolution Job writes a message indicating the source of the problem.</p> </li> <li> <p> <code>FAILED</code>: The Identity Resolution Job did not merge any data. It writes a message indicating the source of the problem.</p> </li> </ul>"""
    job_start_time: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp of when the job was started or will be started.</p>"""
    job_end_time: NotRequired["capo_customer_profiles.types.timestamp.timestamp"]
    """<p>The timestamp of when the job was completed.</p>"""
    job_stats: NotRequired["capo_customer_profiles.types.job_stats.JobStats"]
    """<p>Statistics about an Identity Resolution Job.</p>"""
    exporting_location: NotRequired[
        "capo_customer_profiles.types.exporting_location.ExportingLocation"
    ]
    """<p>The S3 location where the Identity Resolution Job writes result files.</p>"""
    message: NotRequired["capo_customer_profiles.types.string_to2048.stringTo2048"]
    """<p>The error messages that are generated when the Identity Resolution Job runs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IdentityResolutionJob:
    out: IdentityResolutionJob = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("JobId") is not None:
        out["job_id"] = data["JobId"]
    if data.get("Status") is not None:
        import capo_customer_profiles.types.identity_resolution_job_status

        out["status"] = (
            capo_customer_profiles.types.identity_resolution_job_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("JobStartTime") is not None:
        import capo_customer_profiles.types.timestamp

        out["job_start_time"] = (
            capo_customer_profiles.types.timestamp._deserialize_json(
                data["JobStartTime"]
            )
        )
    if data.get("JobEndTime") is not None:
        import capo_customer_profiles.types.timestamp

        out["job_end_time"] = capo_customer_profiles.types.timestamp._deserialize_json(
            data["JobEndTime"]
        )
    if data.get("JobStats") is not None:
        import capo_customer_profiles.types.job_stats

        out["job_stats"] = capo_customer_profiles.types.job_stats._deserialize_json(
            data["JobStats"]
        )
    if data.get("ExportingLocation") is not None:
        import capo_customer_profiles.types.exporting_location

        out["exporting_location"] = (
            capo_customer_profiles.types.exporting_location._deserialize_json(
                data["ExportingLocation"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
