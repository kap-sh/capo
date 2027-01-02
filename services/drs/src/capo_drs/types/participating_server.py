"""Generated from Smithy shape ``com.amazonaws.drs#ParticipatingServer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.launch_actions_status
    import capo_drs.types.launch_status
    import capo_drs.types.recovery_instance_id
    import capo_drs.types.source_server_id


class ParticipatingServer(TypedDict, closed=True):
    source_server_id: NotRequired["capo_drs.types.source_server_id.SourceServerID"]
    """<p>The Source Server ID of a participating server.</p>"""
    recovery_instance_id: NotRequired[
        "capo_drs.types.recovery_instance_id.RecoveryInstanceID"
    ]
    """<p>The Recovery Instance ID of a participating server.</p>"""
    launch_status: NotRequired["capo_drs.types.launch_status.LaunchStatus"]
    """<p>The launch status of a participating server.</p>"""
    launch_actions_status: NotRequired[
        "capo_drs.types.launch_actions_status.LaunchActionsStatus"
    ]
    """<p>The post-launch action runs of a participating server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ParticipatingServer:
    out: ParticipatingServer = {}  # type: ignore[typeddict-item]
    if data.get("sourceServerID") is not None:
        out["source_server_id"] = data["sourceServerID"]
    if data.get("recoveryInstanceID") is not None:
        out["recovery_instance_id"] = data["recoveryInstanceID"]
    if data.get("launchStatus") is not None:
        out["launch_status"] = data["launchStatus"]
    if data.get("launchActionsStatus") is not None:
        import capo_drs.types.launch_actions_status

        out["launch_actions_status"] = (
            capo_drs.types.launch_actions_status._deserialize_json(
                data["launchActionsStatus"]
            )
        )
    return out
