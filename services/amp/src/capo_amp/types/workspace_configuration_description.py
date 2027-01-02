"""Generated from Smithy shape ``com.amazonaws.amp#WorkspaceConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_amp.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amp.types.limits_per_label_set_list
    import capo_amp.types.workspace_configuration_status


class WorkspaceConfigurationDescription(TypedDict, closed=True):
    status: "capo_amp.types.workspace_configuration_status.WorkspaceConfigurationStatus"
    """<p>This structure displays the current status of the workspace configuration, and might also contain a reason for that status.</p>"""
    limits_per_label_set: NotRequired[
        "capo_amp.types.limits_per_label_set_list.LimitsPerLabelSetList"
    ]
    """<p>This is an array of structures, where each structure displays one label sets for the workspace and the limits for that label set.</p>"""
    retention_period_in_days: NotRequired["int"]
    """<p>This field displays how many days that metrics are retained in the workspace.</p>"""
    out_of_order_time_window_in_seconds: NotRequired["int"]
    """<p>This field displays the out of order time window in seconds for accepting out of order samples.</p>"""
    rule_query_offset_in_seconds: NotRequired["int"]
    """<p>This field displays the duration in seconds that rule evaluation queries are offset into the past.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkspaceConfigurationDescription:
    out: WorkspaceConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_amp.types.workspace_configuration_status

        out["status"] = capo_amp.types.workspace_configuration_status._deserialize_json(
            data["status"]
        )
    else:
        raise DeserializationError("WorkspaceConfigurationDescription.status required")
    if data.get("limitsPerLabelSet") is not None:
        import capo_amp.types.limits_per_label_set_list

        out["limits_per_label_set"] = (
            capo_amp.types.limits_per_label_set_list._deserialize_json(
                data["limitsPerLabelSet"]
            )
        )
    if data.get("retentionPeriodInDays") is not None:
        out["retention_period_in_days"] = data["retentionPeriodInDays"]
    if data.get("outOfOrderTimeWindowInSeconds") is not None:
        out["out_of_order_time_window_in_seconds"] = data[
            "outOfOrderTimeWindowInSeconds"
        ]
    if data.get("ruleQueryOffsetInSeconds") is not None:
        out["rule_query_offset_in_seconds"] = data["ruleQueryOffsetInSeconds"]
    return out
