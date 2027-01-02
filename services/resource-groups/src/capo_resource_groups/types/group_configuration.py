"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_configuration_failure_reason
    import capo_resource_groups.types.group_configuration_list
    import capo_resource_groups.types.group_configuration_status


class GroupConfiguration(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_resource_groups.types.group_configuration_list.GroupConfigurationList"
    ]
    """<p>The configuration currently associated with the group and in effect.</p>"""
    proposed_configuration: NotRequired[
        "capo_resource_groups.types.group_configuration_list.GroupConfigurationList"
    ]
    """<p>If present, the new configuration that is in the process of being applied to the group.</p>"""
    status: NotRequired[
        "capo_resource_groups.types.group_configuration_status.GroupConfigurationStatus"
    ]
    """<p>The current status of an attempt to update the group configuration.</p>"""
    failure_reason: NotRequired[
        "capo_resource_groups.types.group_configuration_failure_reason.GroupConfigurationFailureReason"
    ]
    """<p>If present, the reason why a request to update the group configuration failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupConfiguration:
    out: GroupConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Configuration") is not None:
        import capo_resource_groups.types.group_configuration_list

        out["configuration"] = (
            capo_resource_groups.types.group_configuration_list._deserialize_json(
                data["Configuration"]
            )
        )
    if data.get("ProposedConfiguration") is not None:
        import capo_resource_groups.types.group_configuration_list

        out["proposed_configuration"] = (
            capo_resource_groups.types.group_configuration_list._deserialize_json(
                data["ProposedConfiguration"]
            )
        )
    if data.get("Status") is not None:
        import capo_resource_groups.types.group_configuration_status

        out["status"] = (
            capo_resource_groups.types.group_configuration_status._deserialize_json(
                data["Status"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
