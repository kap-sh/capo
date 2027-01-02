"""Generated from Smithy shape ``com.amazonaws.deadline#SessionActionSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.ended_at
    import capo_deadline.types.session_action_definition_summary
    import capo_deadline.types.session_action_id
    import capo_deadline.types.session_action_progress_percent
    import capo_deadline.types.session_action_status
    import capo_deadline.types.started_at
    import capo_deadline.types.task_run_manifest_properties_list_response
    import capo_deadline.types.timestamp


class SessionActionSummary(TypedDict, closed=True):
    session_action_id: "capo_deadline.types.session_action_id.SessionActionId"
    """The session action ID."""
    status: "capo_deadline.types.session_action_status.SessionActionStatus"
    """The status of the session action."""
    started_at: NotRequired["capo_deadline.types.started_at.StartedAt"]
    """The date and time the resource started running."""
    ended_at: NotRequired["capo_deadline.types.ended_at.EndedAt"]
    """The date and time the resource ended running."""
    worker_updated_at: NotRequired["capo_deadline.types.timestamp.Timestamp"]
    """The Linux timestamp of the last date and time that the session action was updated."""
    progress_percent: NotRequired[
        "capo_deadline.types.session_action_progress_percent.SessionActionProgressPercent"
    ]
    """The completion percentage for the session action."""
    manifests: NotRequired[
        "capo_deadline.types.task_run_manifest_properties_list_response.TaskRunManifestPropertiesListResponse"
    ]
    """The list of manifest properties that describe file attachments for the task run."""
    definition: "capo_deadline.types.session_action_definition_summary.SessionActionDefinitionSummary"
    """The session action definition."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SessionActionSummary:
    out: SessionActionSummary = {}  # type: ignore[typeddict-item]
    if data.get("sessionActionId") is not None:
        out["session_action_id"] = data["sessionActionId"]
    else:
        out["session_action_id"] = ""
    if data.get("status") is not None:
        import capo_deadline.types.session_action_status

        out["status"] = capo_deadline.types.session_action_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_deadline.types.session_action_status.SessionActionStatus", ""
        )
    if data.get("startedAt") is not None:
        import capo_deadline.types.started_at

        out["started_at"] = capo_deadline.types.started_at._deserialize_json(
            data["startedAt"]
        )
    if data.get("endedAt") is not None:
        import capo_deadline.types.ended_at

        out["ended_at"] = capo_deadline.types.ended_at._deserialize_json(
            data["endedAt"]
        )
    if data.get("workerUpdatedAt") is not None:
        import capo_deadline.types.timestamp

        out["worker_updated_at"] = capo_deadline.types.timestamp._deserialize_json(
            data["workerUpdatedAt"]
        )
    if data.get("progressPercent") is not None:
        out["progress_percent"] = float(data["progressPercent"])
    if data.get("manifests") is not None:
        import capo_deadline.types.task_run_manifest_properties_list_response

        out["manifests"] = (
            capo_deadline.types.task_run_manifest_properties_list_response._deserialize_json(
                data["manifests"]
            )
        )
    if data.get("definition") is not None:
        import capo_deadline.types.session_action_definition_summary

        out["definition"] = (
            capo_deadline.types.session_action_definition_summary._deserialize_json(
                data["definition"]
            )
        )
    else:
        out["definition"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: SessionActionSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "definition" in value:
        import capo_deadline.types.session_action_definition_summary

        out["definition"] = (
            capo_deadline.types.session_action_definition_summary._redact_sensitive(
                value["definition"]
            )
        )
    return out
