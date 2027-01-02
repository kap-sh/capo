"""Generated from Smithy shape ``com.amazonaws.resourcegroups#AccountSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_lifecycle_events_desired_status
    import capo_resource_groups.types.group_lifecycle_events_status
    import capo_resource_groups.types.group_lifecycle_events_status_message


class AccountSettings(TypedDict, closed=True):
    group_lifecycle_events_desired_status: NotRequired[
        "capo_resource_groups.types.group_lifecycle_events_desired_status.GroupLifecycleEventsDesiredStatus"
    ]
    """<p>The desired target status of the group lifecycle events feature. If</p>"""
    group_lifecycle_events_status: NotRequired[
        "capo_resource_groups.types.group_lifecycle_events_status.GroupLifecycleEventsStatus"
    ]
    """<p>The current status of the group lifecycle events feature.</p>"""
    group_lifecycle_events_status_message: NotRequired[
        "capo_resource_groups.types.group_lifecycle_events_status_message.GroupLifecycleEventsStatusMessage"
    ]
    """<p>The text of any error message occurs during an attempt to turn group lifecycle events on or off.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountSettings:
    out: AccountSettings = {}  # type: ignore[typeddict-item]
    if data.get("GroupLifecycleEventsDesiredStatus") is not None:
        import capo_resource_groups.types.group_lifecycle_events_desired_status

        out["group_lifecycle_events_desired_status"] = (
            capo_resource_groups.types.group_lifecycle_events_desired_status._deserialize_json(
                data["GroupLifecycleEventsDesiredStatus"]
            )
        )
    if data.get("GroupLifecycleEventsStatus") is not None:
        import capo_resource_groups.types.group_lifecycle_events_status

        out["group_lifecycle_events_status"] = (
            capo_resource_groups.types.group_lifecycle_events_status._deserialize_json(
                data["GroupLifecycleEventsStatus"]
            )
        )
    if data.get("GroupLifecycleEventsStatusMessage") is not None:
        out["group_lifecycle_events_status_message"] = data[
            "GroupLifecycleEventsStatusMessage"
        ]
    return out
