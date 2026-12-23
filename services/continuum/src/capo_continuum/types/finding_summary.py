"""Generated from Smithy shape ``com.amazonaws.continuum#FindingSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.code_source_repository
    import capo_continuum.types.environment_id
    import capo_continuum.types.finding_arn
    import capo_continuum.types.finding_category
    import capo_continuum.types.finding_discard_reason
    import capo_continuum.types.finding_file_path
    import capo_continuum.types.finding_id
    import capo_continuum.types.finding_severity_id
    import capo_continuum.types.finding_source
    import capo_continuum.types.finding_status
    import capo_continuum.types.finding_status_message
    import capo_continuum.types.finding_title
    import capo_continuum.types.finding_type
    import capo_continuum.types.issue_id
    import capo_continuum.types.not_pursued_reason
    import capo_continuum.types.scan_run_id
    import capo_continuum.types.source_finding_id


class FindingSummary(TypedDict, closed=True):
    finding_id: "capo_continuum.types.finding_id.FindingId"
    """<p>The identifier of the finding.</p>"""
    finding_arn: "capo_continuum.types.finding_arn.FindingArn"
    """<p>The Amazon Resource Name (ARN) of the finding.</p>"""
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    source: "capo_continuum.types.finding_source.FindingSource"
    """<p>The source.</p>"""
    source_finding_id: "capo_continuum.types.source_finding_id.SourceFindingId"
    """<p>The identifier of the source Finding.</p>"""
    reported_at: "datetime.datetime"
    """<p>The reported At.</p>"""
    status: "capo_continuum.types.finding_status.FindingStatus"
    """<p>The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED, DISCARDED, and NOT_PURSUED are terminal states. A CONFIRMED finding is associated with an issue, which owns the subsequent remediation lifecycle. The finding's own status doesn't change after that.</p>"""
    status_updated_at: "datetime.datetime"
    """<p>The status Updated At.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when the resource was created.</p>"""
    scan_run_id: NotRequired["capo_continuum.types.scan_run_id.ScanRunId"]
    """<p>The identifier of the scan Run.</p>"""
    status_message: NotRequired[
        "capo_continuum.types.finding_status_message.FindingStatusMessage"
    ]
    """<p>The status Message.</p>"""
    discard_reason: NotRequired[
        "capo_continuum.types.finding_discard_reason.FindingDiscardReason"
    ]
    """<p>Why a finding was not escalated into an issue. Present only when status is DISCARDED.</p>"""
    discard_reasoning: NotRequired[
        "capo_continuum.types.finding_status_message.FindingStatusMessage"
    ]
    """<p>The discard Reasoning.</p>"""
    duplicate_of_issue_id: NotRequired["capo_continuum.types.issue_id.IssueId"]
    """<p>The identifier of the duplicate Of Issue.</p>"""
    created_issue_id: NotRequired["capo_continuum.types.issue_id.IssueId"]
    """<p>The identifier of the created Issue.</p>"""
    completed_at: NotRequired["datetime.datetime"]
    """<p>The completed At.</p>"""
    source_repository: NotRequired[
        "capo_continuum.types.code_source_repository.CodeSourceRepository"
    ]
    """The historical repository or archive this item came from. Absent when source lineage is not yet pinned, or when older records cannot be resolved. Absence means unknown, not the currently configured repository. An issue carries its primary finding's source; all sourced members must have compatible repository provenance."""
    type: "capo_continuum.types.finding_type.FindingType"
    """<p>What kind of finding this is, and who produced it.</p>"""
    title: "capo_continuum.types.finding_title.FindingTitle"
    """<p>The title.</p>"""
    severity: "capo_continuum.types.finding_severity_id.FindingSeverityId"
    """<p>The severity.</p>"""
    category: NotRequired["capo_continuum.types.finding_category.FindingCategory"]
    """<p>The category.</p>"""
    file_path: NotRequired["capo_continuum.types.finding_file_path.FindingFilePath"]
    """<p>The file Path.</p>"""
    not_pursued_reason: NotRequired[
        "capo_continuum.types.not_pursued_reason.NotPursuedReason"
    ]
    """<p>May be present when status is NOT_PURSUED: why Continuum did not pursue it. Only findings submitted with CreateCodeFinding are listed when not pursued, so in practice FOCUS_MODE.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FindingSummary) -> dict:
    out: dict = {}
    out["findingId"] = value["finding_id"]
    out["findingArn"] = value["finding_arn"]
    out["environmentId"] = value["environment_id"]
    out["source"] = value["source"]
    out["sourceFindingId"] = value["source_finding_id"]
    import capo_continuum._protocol.serialize

    out["reportedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["reported_at"]
    )
    import capo_continuum.types.finding_status

    out["status"] = capo_continuum.types.finding_status.serialize_json(value["status"])
    import capo_continuum._protocol.serialize

    out["statusUpdatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["status_updated_at"]
    )
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    if "scan_run_id" in value:
        out["scanRunId"] = value["scan_run_id"]
    if "status_message" in value:
        out["statusMessage"] = value["status_message"]
    if "discard_reason" in value:
        import capo_continuum.types.finding_discard_reason

        out["discardReason"] = (
            capo_continuum.types.finding_discard_reason.serialize_json(
                value["discard_reason"]
            )
        )
    if "discard_reasoning" in value:
        out["discardReasoning"] = value["discard_reasoning"]
    if "duplicate_of_issue_id" in value:
        out["duplicateOfIssueId"] = value["duplicate_of_issue_id"]
    if "created_issue_id" in value:
        out["createdIssueId"] = value["created_issue_id"]
    if "completed_at" in value:
        import capo_continuum._protocol.serialize

        out["completedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
            value["completed_at"]
        )
    if "source_repository" in value:
        import capo_continuum.types.code_source_repository

        out["sourceRepository"] = (
            capo_continuum.types.code_source_repository.serialize_json(
                value["source_repository"]
            )
        )
    import capo_continuum.types.finding_type

    out["type"] = capo_continuum.types.finding_type.serialize_json(value["type"])
    out["title"] = value["title"]
    import capo_continuum.types.finding_severity_id

    out["severity"] = capo_continuum.types.finding_severity_id.serialize_json(
        value["severity"]
    )
    if "category" in value:
        out["category"] = value["category"]
    if "file_path" in value:
        out["filePath"] = value["file_path"]
    if "not_pursued_reason" in value:
        import capo_continuum.types.not_pursued_reason

        out["notPursuedReason"] = (
            capo_continuum.types.not_pursued_reason.serialize_json(
                value["not_pursued_reason"]
            )
        )
    return out


def deserialize_json(data: dict) -> FindingSummary:
    out: FindingSummary = {}  # type: ignore[typeddict-item]
    if data.get("findingId") is not None:
        out["finding_id"] = data["findingId"]
    else:
        out["finding_id"] = ""
    if data.get("findingArn") is not None:
        out["finding_arn"] = data["findingArn"]
    else:
        out["finding_arn"] = ""
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("source") is not None:
        out["source"] = data["source"]
    else:
        out["source"] = ""
    if data.get("sourceFindingId") is not None:
        out["source_finding_id"] = data["sourceFindingId"]
    else:
        out["source_finding_id"] = ""
    if data.get("reportedAt") is not None:
        import datetime

        out["reported_at"] = datetime.datetime.fromisoformat(
            data["reportedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["reported_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("status") is not None:
        import capo_continuum.types.finding_status

        out["status"] = capo_continuum.types.finding_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.finding_status.FindingStatus", ""
        )
    if data.get("statusUpdatedAt") is not None:
        import datetime

        out["status_updated_at"] = datetime.datetime.fromisoformat(
            data["statusUpdatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["status_updated_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("scanRunId") is not None:
        out["scan_run_id"] = data["scanRunId"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("discardReason") is not None:
        import capo_continuum.types.finding_discard_reason

        out["discard_reason"] = (
            capo_continuum.types.finding_discard_reason.deserialize_json(
                data["discardReason"]
            )
        )
    if data.get("discardReasoning") is not None:
        out["discard_reasoning"] = data["discardReasoning"]
    if data.get("duplicateOfIssueId") is not None:
        out["duplicate_of_issue_id"] = data["duplicateOfIssueId"]
    if data.get("createdIssueId") is not None:
        out["created_issue_id"] = data["createdIssueId"]
    if data.get("completedAt") is not None:
        import datetime

        out["completed_at"] = datetime.datetime.fromisoformat(
            data["completedAt"].replace("Z", "+00:00")
        )
    if data.get("sourceRepository") is not None:
        import capo_continuum.types.code_source_repository

        out["source_repository"] = (
            capo_continuum.types.code_source_repository.deserialize_json(
                data["sourceRepository"]
            )
        )
    if data.get("type") is not None:
        import capo_continuum.types.finding_type

        out["type"] = capo_continuum.types.finding_type.deserialize_json(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_continuum.types.finding_type.FindingType", "")
    if data.get("title") is not None:
        out["title"] = data["title"]
    else:
        out["title"] = ""
    if data.get("severity") is not None:
        import capo_continuum.types.finding_severity_id

        out["severity"] = capo_continuum.types.finding_severity_id.deserialize_json(
            data["severity"]
        )
    else:
        import typing

        out["severity"] = typing.cast(
            "capo_continuum.types.finding_severity_id.FindingSeverityId", ""
        )
    if data.get("category") is not None:
        out["category"] = data["category"]
    if data.get("filePath") is not None:
        out["file_path"] = data["filePath"]
    if data.get("notPursuedReason") is not None:
        import capo_continuum.types.not_pursued_reason

        out["not_pursued_reason"] = (
            capo_continuum.types.not_pursued_reason.deserialize_json(
                data["notPursuedReason"]
            )
        )
    return out
