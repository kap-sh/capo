"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecycleExecution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time_timestamp
    import capo_imagebuilder.types.lifecycle_execution_id
    import capo_imagebuilder.types.lifecycle_execution_resources_impacted_summary
    import capo_imagebuilder.types.lifecycle_execution_state
    import capo_imagebuilder.types.lifecycle_policy_arn


class LifecycleExecution(TypedDict, closed=True):
    lifecycle_execution_id: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_id.LifecycleExecutionId"
    ]
    """<p>Identifies the lifecycle policy runtime instance.</p>"""
    lifecycle_policy_arn: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_arn.LifecyclePolicyArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the lifecycle policy that ran.</p>"""
    resources_impacted_summary: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_resources_impacted_summary.LifecycleExecutionResourcesImpactedSummary"
    ]
    """<p>A summary flag that indicates whether the lifecycle execution identified any resources to take lifecycle actions on.</p>"""
    state: NotRequired[
        "capo_imagebuilder.types.lifecycle_execution_state.LifecycleExecutionState"
    ]
    """<p>Runtime state that reports whether the lifecycle execution is in progress, succeeded, or failed.</p>"""
    start_time: NotRequired[
        "capo_imagebuilder.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The timestamp when the lifecycle runtime instance started.</p>"""
    end_time: NotRequired[
        "capo_imagebuilder.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>The timestamp when the lifecycle runtime instance completed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifecycleExecution:
    out: LifecycleExecution = {}  # type: ignore[typeddict-item]
    if data.get("lifecycleExecutionId") is not None:
        out["lifecycle_execution_id"] = data["lifecycleExecutionId"]
    if data.get("lifecyclePolicyArn") is not None:
        out["lifecycle_policy_arn"] = data["lifecyclePolicyArn"]
    if data.get("resourcesImpactedSummary") is not None:
        import capo_imagebuilder.types.lifecycle_execution_resources_impacted_summary

        out["resources_impacted_summary"] = (
            capo_imagebuilder.types.lifecycle_execution_resources_impacted_summary._deserialize_json(
                data["resourcesImpactedSummary"]
            )
        )
    if data.get("state") is not None:
        import capo_imagebuilder.types.lifecycle_execution_state

        out["state"] = (
            capo_imagebuilder.types.lifecycle_execution_state._deserialize_json(
                data["state"]
            )
        )
    if data.get("startTime") is not None:
        import capo_imagebuilder.types.date_time_timestamp

        out["start_time"] = (
            capo_imagebuilder.types.date_time_timestamp._deserialize_json(
                data["startTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_imagebuilder.types.date_time_timestamp

        out["end_time"] = capo_imagebuilder.types.date_time_timestamp._deserialize_json(
            data["endTime"]
        )
    return out
