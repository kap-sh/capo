"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#DescribeAppOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.description
    import capo_simspaceweaver.types.launch_overrides
    import capo_simspaceweaver.types.sim_space_weaver_long_resource_name
    import capo_simspaceweaver.types.sim_space_weaver_resource_name
    import capo_simspaceweaver.types.simulation_app_endpoint_info
    import capo_simspaceweaver.types.simulation_app_status
    import capo_simspaceweaver.types.simulation_app_target_status


class DescribeAppOutput(TypedDict, closed=True):
    name: NotRequired[
        "capo_simspaceweaver.types.sim_space_weaver_long_resource_name.SimSpaceWeaverLongResourceName"
    ]
    """<p>The name of the app.</p>"""
    simulation: NotRequired[
        "capo_simspaceweaver.types.sim_space_weaver_resource_name.SimSpaceWeaverResourceName"
    ]
    """<p>The name of the simulation of the app.</p>"""
    domain: NotRequired[
        "capo_simspaceweaver.types.sim_space_weaver_resource_name.SimSpaceWeaverResourceName"
    ]
    """<p>The name of the domain of the app.</p>"""
    status: NotRequired[
        "capo_simspaceweaver.types.simulation_app_status.SimulationAppStatus"
    ]
    """<p>The current lifecycle state of the custom app.</p>"""
    target_status: NotRequired[
        "capo_simspaceweaver.types.simulation_app_target_status.SimulationAppTargetStatus"
    ]
    """<p>The desired lifecycle state of the custom app.</p>"""
    launch_overrides: NotRequired[
        "capo_simspaceweaver.types.launch_overrides.LaunchOverrides"
    ]
    description: NotRequired["capo_simspaceweaver.types.description.Description"]
    """<p>The description of the app.</p>"""
    endpoint_info: NotRequired[
        "capo_simspaceweaver.types.simulation_app_endpoint_info.SimulationAppEndpointInfo"
    ]
    """<p>Information about the network endpoint for the custom app. You can use the endpoint to connect to the custom app.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAppOutput:
    out: DescribeAppOutput = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Simulation") is not None:
        out["simulation"] = data["Simulation"]
    if data.get("Domain") is not None:
        out["domain"] = data["Domain"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("TargetStatus") is not None:
        out["target_status"] = data["TargetStatus"]
    if data.get("LaunchOverrides") is not None:
        import capo_simspaceweaver.types.launch_overrides

        out["launch_overrides"] = (
            capo_simspaceweaver.types.launch_overrides._deserialize_json(
                data["LaunchOverrides"]
            )
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("EndpointInfo") is not None:
        import capo_simspaceweaver.types.simulation_app_endpoint_info

        out["endpoint_info"] = (
            capo_simspaceweaver.types.simulation_app_endpoint_info._deserialize_json(
                data["EndpointInfo"]
            )
        )
    return out
