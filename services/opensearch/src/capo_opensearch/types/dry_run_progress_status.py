"""Generated from Smithy shape ``com.amazonaws.opensearch#DryRunProgressStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.accepted_warnings_list
    import capo_opensearch.types.guid
    import capo_opensearch.types.string
    import capo_opensearch.types.validation_failures


class DryRunProgressStatus(TypedDict, closed=True):
    dry_run_id: "capo_opensearch.types.guid.GUID"
    """<p>The unique identifier of the dry run.</p>"""
    dry_run_status: "capo_opensearch.types.string.String"
    """<p>The current status of the dry run.</p>"""
    creation_date: "capo_opensearch.types.string.String"
    """<p>The timestamp when the dry run was initiated.</p>"""
    update_date: "capo_opensearch.types.string.String"
    """<p>The timestamp when the dry run was last updated.</p>"""
    validation_failures: NotRequired[
        "capo_opensearch.types.validation_failures.ValidationFailures"
    ]
    """<p>The validation failures that occurred as a result of the dry run.</p>"""
    accepted_warnings: NotRequired[
        "capo_opensearch.types.accepted_warnings_list.AcceptedWarningsList"
    ]
    """<p>The list of advisory warning codes that were accepted for the configuration change.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DryRunProgressStatus:
    out: DryRunProgressStatus = {}  # type: ignore[typeddict-item]
    if data.get("DryRunId") is not None:
        out["dry_run_id"] = data["DryRunId"]
    else:
        out["dry_run_id"] = ""
    if data.get("DryRunStatus") is not None:
        out["dry_run_status"] = data["DryRunStatus"]
    else:
        out["dry_run_status"] = ""
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    else:
        out["creation_date"] = ""
    if data.get("UpdateDate") is not None:
        out["update_date"] = data["UpdateDate"]
    else:
        out["update_date"] = ""
    if data.get("ValidationFailures") is not None:
        import capo_opensearch.types.validation_failures

        out["validation_failures"] = (
            capo_opensearch.types.validation_failures._deserialize_json(
                data["ValidationFailures"]
            )
        )
    if data.get("AcceptedWarnings") is not None:
        import capo_opensearch.types.accepted_warnings_list

        out["accepted_warnings"] = (
            capo_opensearch.types.accepted_warnings_list._deserialize_json(
                data["AcceptedWarnings"]
            )
        )
    return out
