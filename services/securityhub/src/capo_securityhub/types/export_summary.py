"""Generated from Smithy shape ``com.amazonaws.securityhub#ExportSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.export_data_type
    import capo_securityhub.types.export_destination
    import capo_securityhub.types.export_failure_code
    import capo_securityhub.types.export_job_id
    import capo_securityhub.types.export_name
    import capo_securityhub.types.export_output_summary
    import capo_securityhub.types.export_scopes
    import capo_securityhub.types.export_status
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.timestamp


class ExportSummary(TypedDict, closed=True):
    export_job_id: NotRequired["capo_securityhub.types.export_job_id.ExportJobId"]
    """<p>The unique identifier of the export job.</p>"""
    name: NotRequired["capo_securityhub.types.export_name.ExportName"]
    """<p>The user-provided name of the export job, if one was specified.</p>"""
    status: NotRequired["capo_securityhub.types.export_status.ExportStatus"]
    """<p>The current state of the export job.</p>"""
    data_type: NotRequired["capo_securityhub.types.export_data_type.ExportDataType"]
    """<p>The category of data that the export job produces.</p>"""
    output_configuration: NotRequired[
        "capo_securityhub.types.export_output_summary.ExportOutputSummary"
    ]
    """<p>The output configuration of the export job. For findings exports, this reports the output format. Present only for findings exports; absent for other data types.</p>"""
    scopes: NotRequired["capo_securityhub.types.export_scopes.ExportScopes"]
    """<p>The organization scopes that the export job was started with, echoed verbatim. Absent if the caller didn't supply <code>Scopes</code>.</p>"""
    destination: NotRequired[
        "capo_securityhub.types.export_destination.ExportDestination"
    ]
    """<p>The destination that the export job writes to.</p>"""
    failure_code: NotRequired[
        "capo_securityhub.types.export_failure_code.ExportFailureCode"
    ]
    """<p>A code that classifies why the export job failed. Present only when <code>Status</code> is <code>FAILED</code>.</p>"""
    failure_message: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>A human-readable message about why the export job failed. Present only when <code>Status</code> is <code>FAILED</code>.</p>"""
    started_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The time when the export job was created.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""
    ended_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The time when the export job reached a terminal state. Absent while the job is <code>RUNNING</code>.</p> <p>For more information about the validation and formatting of timestamp fields in Security Hub, see <a href="https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps">Timestamps</a>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportSummary:
    out: ExportSummary = {}  # type: ignore[typeddict-item]
    if data.get("ExportJobId") is not None:
        out["export_job_id"] = data["ExportJobId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_securityhub.types.export_status

        out["status"] = capo_securityhub.types.export_status._deserialize_json(
            data["Status"]
        )
    if data.get("DataType") is not None:
        import capo_securityhub.types.export_data_type

        out["data_type"] = capo_securityhub.types.export_data_type._deserialize_json(
            data["DataType"]
        )
    if data.get("OutputConfiguration") is not None:
        import capo_securityhub.types.export_output_summary

        out["output_configuration"] = (
            capo_securityhub.types.export_output_summary._deserialize_json(
                data["OutputConfiguration"]
            )
        )
    if data.get("Scopes") is not None:
        import capo_securityhub.types.export_scopes

        out["scopes"] = capo_securityhub.types.export_scopes._deserialize_json(
            data["Scopes"]
        )
    if data.get("Destination") is not None:
        import capo_securityhub.types.export_destination

        out["destination"] = (
            capo_securityhub.types.export_destination._deserialize_json(
                data["Destination"]
            )
        )
    if data.get("FailureCode") is not None:
        import capo_securityhub.types.export_failure_code

        out["failure_code"] = (
            capo_securityhub.types.export_failure_code._deserialize_json(
                data["FailureCode"]
            )
        )
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("StartedAt") is not None:
        import capo_securityhub.types.timestamp

        out["started_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_securityhub.types.timestamp

        out["ended_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["EndedAt"]
        )
    return out
