"""Generated from Smithy shape ``com.amazonaws.codestarconnections#RepositorySyncAttempt``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codestar_connections.types.repository_sync_event_list
    import capo_codestar_connections.types.repository_sync_status
    import capo_codestar_connections.types.timestamp


class RepositorySyncAttempt(TypedDict, closed=True):
    started_at: "capo_codestar_connections.types.timestamp.Timestamp"
    """<p>The start time of a specific sync attempt.</p>"""
    status: (
        "capo_codestar_connections.types.repository_sync_status.RepositorySyncStatus"
    )
    """<p>The status of a specific sync attempt. The following are valid statuses:</p> <ul> <li> <p>INITIATED - A repository sync attempt has been created and will begin soon.</p> </li> <li> <p>IN_PROGRESS - A repository sync attempt has started and work is being done to reconcile the branch.</p> </li> <li> <p>SUCCEEDED - The repository sync attempt has completed successfully.</p> </li> <li> <p>FAILED - The repository sync attempt has failed.</p> </li> <li> <p>QUEUED - The repository sync attempt didn't execute and was queued.</p> </li> </ul>"""
    events: "capo_codestar_connections.types.repository_sync_event_list.RepositorySyncEventList"
    """<p>The events associated with a specific sync attempt.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> RepositorySyncAttempt:
    out: RepositorySyncAttempt = {}  # type: ignore[typeddict-item]
    if data.get("StartedAt") is not None:
        import capo_codestar_connections.types.timestamp

        out["started_at"] = (
            capo_codestar_connections.types.timestamp._deserialize_aws_json_1_0(
                data["StartedAt"]
            )
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("Status") is not None:
        import capo_codestar_connections.types.repository_sync_status

        out["status"] = (
            capo_codestar_connections.types.repository_sync_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_codestar_connections.types.repository_sync_status.RepositorySyncStatus",
            "",
        )
    if data.get("Events") is not None:
        import capo_codestar_connections.types.repository_sync_event_list

        out["events"] = (
            capo_codestar_connections.types.repository_sync_event_list._deserialize_aws_json_1_0(
                data["Events"]
            )
        )
    else:
        out["events"] = []
    return out
