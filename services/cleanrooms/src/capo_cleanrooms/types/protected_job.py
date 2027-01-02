"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ProtectedJob``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cleanrooms.types.account_id
    import capo_cleanrooms.types.membership_arn
    import capo_cleanrooms.types.membership_identifier
    import capo_cleanrooms.types.protected_job_compute_configuration
    import capo_cleanrooms.types.protected_job_error
    import capo_cleanrooms.types.protected_job_identifier
    import capo_cleanrooms.types.protected_job_parameters
    import capo_cleanrooms.types.protected_job_result
    import capo_cleanrooms.types.protected_job_result_configuration_output
    import capo_cleanrooms.types.protected_job_statistics
    import capo_cleanrooms.types.protected_job_status


class ProtectedJob(TypedDict, closed=True):
    id: "capo_cleanrooms.types.protected_job_identifier.ProtectedJobIdentifier"
    """<p>The identifier for a protected job instance.</p>"""
    membership_id: "capo_cleanrooms.types.membership_identifier.MembershipIdentifier"
    """<p>he identifier for the membership.</p>"""
    membership_arn: "capo_cleanrooms.types.membership_arn.MembershipArn"
    """<p>The ARN of the membership.</p>"""
    create_time: "datetime.datetime"
    """<p> The creation time of the protected job.</p>"""
    job_parameters: NotRequired[
        "capo_cleanrooms.types.protected_job_parameters.ProtectedJobParameters"
    ]
    """<p> The job parameters for the protected job.</p>"""
    status: "capo_cleanrooms.types.protected_job_status.ProtectedJobStatus"
    """<p> The status of the protected job.</p>"""
    result_configuration: NotRequired[
        "capo_cleanrooms.types.protected_job_result_configuration_output.ProtectedJobResultConfigurationOutput"
    ]
    """<p>Contains any details needed to write the job results.</p>"""
    statistics: NotRequired[
        "capo_cleanrooms.types.protected_job_statistics.ProtectedJobStatistics"
    ]
    """<p> The statistics of the protected job.</p>"""
    result: NotRequired["capo_cleanrooms.types.protected_job_result.ProtectedJobResult"]
    """<p> The result of the protected job.</p>"""
    error: NotRequired["capo_cleanrooms.types.protected_job_error.ProtectedJobError"]
    """<p> The error from the protected job.</p>"""
    compute_configuration: NotRequired[
        "capo_cleanrooms.types.protected_job_compute_configuration.ProtectedJobComputeConfiguration"
    ]
    """<p>The compute configuration for the protected job.</p>"""
    job_compute_payer_account_id: NotRequired[
        "capo_cleanrooms.types.account_id.AccountId"
    ]
    """<p>The account ID of the member that pays for the job compute costs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProtectedJob:
    out: ProtectedJob = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("membershipId") is not None:
        out["membership_id"] = data["membershipId"]
    else:
        out["membership_id"] = ""
    if data.get("membershipArn") is not None:
        out["membership_arn"] = data["membershipArn"]
    else:
        out["membership_arn"] = ""
    if data.get("createTime") is not None:
        import capo_cleanrooms.types._prelude.timestamp

        out["create_time"] = capo_cleanrooms.types._prelude.timestamp._deserialize_json(
            data["createTime"]
        )
    else:
        import datetime

        out["create_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("jobParameters") is not None:
        import capo_cleanrooms.types.protected_job_parameters

        out["job_parameters"] = (
            capo_cleanrooms.types.protected_job_parameters._deserialize_json(
                data["jobParameters"]
            )
        )
    if data.get("status") is not None:
        import capo_cleanrooms.types.protected_job_status

        out["status"] = capo_cleanrooms.types.protected_job_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_cleanrooms.types.protected_job_status.ProtectedJobStatus", ""
        )
    if data.get("resultConfiguration") is not None:
        import capo_cleanrooms.types.protected_job_result_configuration_output

        out["result_configuration"] = (
            capo_cleanrooms.types.protected_job_result_configuration_output._deserialize_json(
                data["resultConfiguration"]
            )
        )
    if data.get("statistics") is not None:
        import capo_cleanrooms.types.protected_job_statistics

        out["statistics"] = (
            capo_cleanrooms.types.protected_job_statistics._deserialize_json(
                data["statistics"]
            )
        )
    if data.get("result") is not None:
        import capo_cleanrooms.types.protected_job_result

        out["result"] = capo_cleanrooms.types.protected_job_result._deserialize_json(
            data["result"]
        )
    if data.get("error") is not None:
        import capo_cleanrooms.types.protected_job_error

        out["error"] = capo_cleanrooms.types.protected_job_error._deserialize_json(
            data["error"]
        )
    if data.get("computeConfiguration") is not None:
        import capo_cleanrooms.types.protected_job_compute_configuration

        out["compute_configuration"] = (
            capo_cleanrooms.types.protected_job_compute_configuration._deserialize_json(
                data["computeConfiguration"]
            )
        )
    if data.get("jobComputePayerAccountId") is not None:
        out["job_compute_payer_account_id"] = data["jobComputePayerAccountId"]
    return out


def _redact_sensitive(value: ProtectedJob) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job_parameters" in value:
        import capo_cleanrooms.types.protected_job_parameters

        out["job_parameters"] = (
            capo_cleanrooms.types.protected_job_parameters._redact_sensitive(
                value["job_parameters"]
            )
        )
    return out
