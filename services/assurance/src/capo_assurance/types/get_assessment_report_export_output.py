"""Generated from Smithy shape ``com.amazonaws.assurance#GetAssessmentReportExportOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_report_control_id_list
    import capo_assurance.types.export_failure_message
    import capo_assurance.types.export_failure_reason
    import capo_assurance.types.export_id
    import capo_assurance.types.export_status
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version


class GetAssessmentReportExportOutput(TypedDict, closed=True):
    export_id: "capo_assurance.types.export_id.ExportId"
    """<p>The identifier of the export.</p>"""
    status: "capo_assurance.types.export_status.ExportStatus"
    """<p>The status of the export. The status is one of the following values:</p> <ul> <li> <p> <code>QUEUED</code> – The export is waiting to start.</p> </li> <li> <p> <code>IN_PROGRESS</code> – AWS Assurance is preparing the report.</p> </li> <li> <p> <code>COMPLETED</code> – The report is ready. Call <code>GetAssessmentReportContent</code> to get it.</p> </li> <li> <p> <code>FAILED</code> – AWS Assurance couldn't prepare the report. <code>failureReason</code> and <code>failureMessage</code> describe the failure.</p> </li> </ul>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the framework the report covers.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the framework.</p>"""
    created_at: "datetime.datetime"
    """<p>The time when the export started.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time when the export status last changed.</p>"""
    control_ids: NotRequired[
        "capo_assurance.types.assessment_report_control_id_list.AssessmentReportControlIdList"
    ]
    """<p>The control that the report covers. This field is absent when the report covers the whole framework.</p>"""
    failure_reason: NotRequired[
        "capo_assurance.types.export_failure_reason.ExportFailureReason"
    ]
    """<p>The reason that the export failed. This field is present only when <code>status</code> is <code>FAILED</code>. The reason is one of the following values:</p> <ul> <li> <p> <code>ENCRYPTED_CONTENT_UNREADABLE</code> – AWS Assurance couldn't decrypt content that the report needs. Restore access to the environment's AWS KMS key, and then start a new export.</p> </li> <li> <p> <code>SYSTEM_ERROR</code> – AWS Assurance couldn't prepare the report. Start a new export to try again.</p> </li> </ul>"""
    failure_message: NotRequired[
        "capo_assurance.types.export_failure_message.ExportFailureMessage"
    ]
    """<p>A description of the failure. This field is present only when <code>status</code> is <code>FAILED</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAssessmentReportExportOutput) -> dict:
    out: dict = {}
    out["exportId"] = value["export_id"]
    import capo_assurance.types.export_status

    out["status"] = capo_assurance.types.export_status.serialize_cbor(value["status"])
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    import capo_assurance.types._prelude.timestamp

    out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_assurance.types._prelude.timestamp

    out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "control_ids" in value:
        import capo_assurance.types.assessment_report_control_id_list

        out["controlIds"] = (
            capo_assurance.types.assessment_report_control_id_list.serialize_cbor(
                value["control_ids"]
            )
        )
    if "failure_reason" in value:
        import capo_assurance.types.export_failure_reason

        out["failureReason"] = (
            capo_assurance.types.export_failure_reason.serialize_cbor(
                value["failure_reason"]
            )
        )
    if "failure_message" in value:
        out["failureMessage"] = value["failure_message"]
    return out


def deserialize_cbor(data: dict) -> GetAssessmentReportExportOutput:
    out: GetAssessmentReportExportOutput = {}  # type: ignore[typeddict-item]
    if data.get("exportId") is not None:
        out["export_id"] = data["exportId"]
    else:
        out["export_id"] = ""
    if data.get("status") is not None:
        import capo_assurance.types.export_status

        out["status"] = capo_assurance.types.export_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.export_status.ExportStatus", ""
        )
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("controlIds") is not None:
        import capo_assurance.types.assessment_report_control_id_list

        out["control_ids"] = (
            capo_assurance.types.assessment_report_control_id_list.deserialize_cbor(
                data["controlIds"]
            )
        )
    if data.get("failureReason") is not None:
        import capo_assurance.types.export_failure_reason

        out["failure_reason"] = (
            capo_assurance.types.export_failure_reason.deserialize_cbor(
                data["failureReason"]
            )
        )
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    return out


def redact_sensitive(value: GetAssessmentReportExportOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "failure_message" in value:
        out["failure_message"] = "*** Sensitive Data Redacted ***"
    return out
