"""Generated from Smithy shape ``com.amazonaws.appconfig#Environment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.description
    import capo_appconfig.types.environment_state
    import capo_appconfig.types.id
    import capo_appconfig.types.monitor_list
    import capo_appconfig.types.name


class Environment(TypedDict, closed=True):
    application_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The application ID.</p>"""
    id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The environment ID.</p>"""
    name: NotRequired["capo_appconfig.types.name.Name"]
    """<p>The name of the environment.</p>"""
    description: NotRequired["capo_appconfig.types.description.Description"]
    """<p>The description of the environment.</p>"""
    state: NotRequired["capo_appconfig.types.environment_state.EnvironmentState"]
    """<p>The state of the environment. An environment can be in one of the following states: <code>READY_FOR_DEPLOYMENT</code>, <code>DEPLOYING</code>, <code>ROLLING_BACK</code>, or <code>ROLLED_BACK</code> </p>"""
    monitors: NotRequired["capo_appconfig.types.monitor_list.MonitorList"]
    """<p>Amazon CloudWatch alarms monitored during the deployment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Environment:
    out: Environment = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("State") is not None:
        import capo_appconfig.types.environment_state

        out["state"] = capo_appconfig.types.environment_state._deserialize_json(
            data["State"]
        )
    if data.get("Monitors") is not None:
        import capo_appconfig.types.monitor_list

        out["monitors"] = capo_appconfig.types.monitor_list._deserialize_json(
            data["Monitors"]
        )
    return out
