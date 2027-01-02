"""Generated from Smithy shape ``com.amazonaws.backup#GetLegalHoldOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.arn
    import capo_backup.types.legal_hold_status
    import capo_backup.types.recovery_point_selection
    import capo_backup.types.string
    import capo_backup.types.timestamp


class GetLegalHoldOutput(TypedDict, closed=True):
    title: NotRequired["capo_backup.types.string.string"]
    """<p>The title of the legal hold.</p>"""
    status: NotRequired["capo_backup.types.legal_hold_status.LegalHoldStatus"]
    """<p>The status of the legal hold.</p>"""
    description: NotRequired["capo_backup.types.string.string"]
    """<p>The description of the legal hold.</p>"""
    cancel_description: NotRequired["capo_backup.types.string.string"]
    """<p>The reason for removing the legal hold.</p>"""
    legal_hold_id: NotRequired["capo_backup.types.string.string"]
    """<p>The ID of the legal hold.</p>"""
    legal_hold_arn: NotRequired["capo_backup.types.arn.ARN"]
    """<p>The framework ARN for the specified legal hold. The format of the ARN depends on the resource type.</p>"""
    creation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The time when the legal hold was created.</p>"""
    cancellation_date: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The time when the legal hold was cancelled.</p>"""
    retain_record_until: NotRequired["capo_backup.types.timestamp.timestamp"]
    """<p>The date and time until which the legal hold record is retained.</p>"""
    recovery_point_selection: NotRequired[
        "capo_backup.types.recovery_point_selection.RecoveryPointSelection"
    ]
    """<p>The criteria to assign a set of resources, such as resource types or backup vaults.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLegalHoldOutput:
    out: GetLegalHoldOutput = {}  # type: ignore[typeddict-item]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("Status") is not None:
        import capo_backup.types.legal_hold_status

        out["status"] = capo_backup.types.legal_hold_status._deserialize_json(
            data["Status"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CancelDescription") is not None:
        out["cancel_description"] = data["CancelDescription"]
    if data.get("LegalHoldId") is not None:
        out["legal_hold_id"] = data["LegalHoldId"]
    if data.get("LegalHoldArn") is not None:
        out["legal_hold_arn"] = data["LegalHoldArn"]
    if data.get("CreationDate") is not None:
        import capo_backup.types.timestamp

        out["creation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["CreationDate"]
        )
    if data.get("CancellationDate") is not None:
        import capo_backup.types.timestamp

        out["cancellation_date"] = capo_backup.types.timestamp._deserialize_json(
            data["CancellationDate"]
        )
    if data.get("RetainRecordUntil") is not None:
        import capo_backup.types.timestamp

        out["retain_record_until"] = capo_backup.types.timestamp._deserialize_json(
            data["RetainRecordUntil"]
        )
    if data.get("RecoveryPointSelection") is not None:
        import capo_backup.types.recovery_point_selection

        out["recovery_point_selection"] = (
            capo_backup.types.recovery_point_selection._deserialize_json(
                data["RecoveryPointSelection"]
            )
        )
    return out
