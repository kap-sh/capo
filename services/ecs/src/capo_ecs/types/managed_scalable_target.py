"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedScalableTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.integer
    import capo_ecs.types.managed_resource_status
    import capo_ecs.types.string
    import capo_ecs.types.timestamp


class ManagedScalableTarget(TypedDict, closed=True):
    arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the scalable target.</p>"""
    status: "capo_ecs.types.managed_resource_status.ManagedResourceStatus"
    """<p>The status of the scalable target.</p>"""
    status_reason: NotRequired["capo_ecs.types.string.String"]
    """<p>Information about why the scalable target is in the current status.</p>"""
    updated_at: "capo_ecs.types.timestamp.Timestamp"
    """<p>The Unix timestamp for when the target was most recently updated.</p>"""
    min_capacity: "capo_ecs.types.integer.Integer"
    """<p>The minimum value to scale to in response to a scale-in activity.</p>"""
    max_capacity: "capo_ecs.types.integer.Integer"
    """<p>The maximum value to scale to in response to a scale-out activity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ManagedScalableTarget:
    out: ManagedScalableTarget = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        import capo_ecs.types.managed_resource_status

        out["status"] = (
            capo_ecs.types.managed_resource_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_ecs.types.managed_resource_status.ManagedResourceStatus", ""
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("updatedAt") is not None:
        import capo_ecs.types.timestamp

        out["updated_at"] = capo_ecs.types.timestamp._deserialize_aws_json_1_1(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("minCapacity") is not None:
        out["min_capacity"] = data["minCapacity"]
    else:
        out["min_capacity"] = 0
    if data.get("maxCapacity") is not None:
        out["max_capacity"] = data["maxCapacity"]
    else:
        out["max_capacity"] = 0
    return out
