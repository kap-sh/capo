"""Generated from Smithy shape ``com.amazonaws.greengrassv2#InstalledComponent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.component_name_string
    import capo_greengrassv2.types.component_version_string
    import capo_greengrassv2.types.installed_component_lifecycle_state
    import capo_greengrassv2.types.installed_component_lifecycle_status_code_list
    import capo_greengrassv2.types.is_root
    import capo_greengrassv2.types.lifecycle_state_details
    import capo_greengrassv2.types.non_empty_string
    import capo_greengrassv2.types.timestamp


class InstalledComponent(TypedDict, closed=True):
    component_name: NotRequired[
        "capo_greengrassv2.types.component_name_string.ComponentNameString"
    ]
    """<p>The name of the component.</p>"""
    component_version: NotRequired[
        "capo_greengrassv2.types.component_version_string.ComponentVersionString"
    ]
    """<p>The version of the component.</p>"""
    lifecycle_state: NotRequired[
        "capo_greengrassv2.types.installed_component_lifecycle_state.InstalledComponentLifecycleState"
    ]
    """<p>The lifecycle state of the component.</p>"""
    lifecycle_state_details: NotRequired[
        "capo_greengrassv2.types.lifecycle_state_details.LifecycleStateDetails"
    ]
    """<p>A detailed response about the lifecycle state of the component that explains the reason why a component has an error or is broken.</p>"""
    is_root: "capo_greengrassv2.types.is_root.IsRoot"
    """<p>Whether or not the component is a root component.</p>"""
    last_status_change_timestamp: NotRequired[
        "capo_greengrassv2.types.timestamp.Timestamp"
    ]
    """<p>The status of how current the data is.</p> <p>This response is based off of component state changes. The status reflects component disruptions and deployments. If a component only sees a configuration update during a deployment, it might not undergo a state change and this status would not be updated.</p>"""
    last_reported_timestamp: NotRequired["capo_greengrassv2.types.timestamp.Timestamp"]
    """<p>The last time the Greengrass core device sent a message containing a component's state to the Amazon Web Services Cloud.</p> <p>A component does not need to see a state change for this field to update.</p>"""
    last_installation_source: NotRequired[
        "capo_greengrassv2.types.non_empty_string.NonEmptyString"
    ]
    """<p>The most recent deployment source that brought the component to the Greengrass core device. For a thing group deployment or thing deployment, the source will be the ID of the last deployment that contained the component. For local deployments it will be <code>LOCAL</code>.</p> <note> <p>Any deployment will attempt to reinstall currently broken components on the device, which will update the last installation source.</p> </note>"""
    lifecycle_status_codes: NotRequired[
        "capo_greengrassv2.types.installed_component_lifecycle_status_code_list.InstalledComponentLifecycleStatusCodeList"
    ]
    """<p>The status codes that indicate the reason for failure whenever the <code>lifecycleState</code> has an error or is in a broken state.</p> <note> <p>Greengrass nucleus v2.8.0 or later is required to get an accurate <code>lifecycleStatusCodes</code> response. This response can be inaccurate in earlier Greengrass nucleus versions.</p> </note>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstalledComponent:
    out: InstalledComponent = {}  # type: ignore[typeddict-item]
    if data.get("componentName") is not None:
        out["component_name"] = data["componentName"]
    if data.get("componentVersion") is not None:
        out["component_version"] = data["componentVersion"]
    if data.get("lifecycleState") is not None:
        import capo_greengrassv2.types.installed_component_lifecycle_state

        out["lifecycle_state"] = (
            capo_greengrassv2.types.installed_component_lifecycle_state._deserialize_json(
                data["lifecycleState"]
            )
        )
    if data.get("lifecycleStateDetails") is not None:
        out["lifecycle_state_details"] = data["lifecycleStateDetails"]
    if data.get("isRoot") is not None:
        out["is_root"] = data["isRoot"]
    else:
        out["is_root"] = False
    if data.get("lastStatusChangeTimestamp") is not None:
        import capo_greengrassv2.types.timestamp

        out["last_status_change_timestamp"] = (
            capo_greengrassv2.types.timestamp._deserialize_json(
                data["lastStatusChangeTimestamp"]
            )
        )
    if data.get("lastReportedTimestamp") is not None:
        import capo_greengrassv2.types.timestamp

        out["last_reported_timestamp"] = (
            capo_greengrassv2.types.timestamp._deserialize_json(
                data["lastReportedTimestamp"]
            )
        )
    if data.get("lastInstallationSource") is not None:
        out["last_installation_source"] = data["lastInstallationSource"]
    if data.get("lifecycleStatusCodes") is not None:
        import capo_greengrassv2.types.installed_component_lifecycle_status_code_list

        out["lifecycle_status_codes"] = (
            capo_greengrassv2.types.installed_component_lifecycle_status_code_list._deserialize_json(
                data["lifecycleStatusCodes"]
            )
        )
    return out
