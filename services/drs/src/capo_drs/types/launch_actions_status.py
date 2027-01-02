"""Generated from Smithy shape ``com.amazonaws.drs#LaunchActionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.iso8601_datetime_string
    import capo_drs.types.launch_action_runs


class LaunchActionsStatus(TypedDict, closed=True):
    ssm_agent_discovery_datetime: NotRequired[
        "capo_drs.types.iso8601_datetime_string.ISO8601DatetimeString"
    ]
    """<p>Time where the AWS Systems Manager was detected as running on the launched instance.</p>"""
    runs: NotRequired["capo_drs.types.launch_action_runs.LaunchActionRuns"]
    """<p>List of post launch action status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LaunchActionsStatus:
    out: LaunchActionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("ssmAgentDiscoveryDatetime") is not None:
        out["ssm_agent_discovery_datetime"] = data["ssmAgentDiscoveryDatetime"]
    if data.get("runs") is not None:
        import capo_drs.types.launch_action_runs

        out["runs"] = capo_drs.types.launch_action_runs._deserialize_json(data["runs"])
    return out
