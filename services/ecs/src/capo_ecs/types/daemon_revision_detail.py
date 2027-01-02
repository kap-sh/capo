"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonRevisionDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.daemon_capacity_provider_list
    import capo_ecs.types.integer
    import capo_ecs.types.string


class DaemonRevisionDetail(TypedDict, closed=True):
    arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the daemon revision.</p>"""
    capacity_providers: NotRequired[
        "capo_ecs.types.daemon_capacity_provider_list.DaemonCapacityProviderList"
    ]
    """<p>The capacity providers associated with this daemon revision.</p>"""
    total_running_count: "capo_ecs.types.integer.Integer"
    """<p>The total number of daemon tasks running for this revision.</p>"""
    total_without_daemon_count: "capo_ecs.types.integer.Integer"
    """<p>The total number of instances running without the daemon task for this revision, across all capacity providers. These instances aren't included in <code>totalRunningCount</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DaemonRevisionDetail:
    out: DaemonRevisionDetail = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("capacityProviders") is not None:
        import capo_ecs.types.daemon_capacity_provider_list

        out["capacity_providers"] = (
            capo_ecs.types.daemon_capacity_provider_list._deserialize_aws_json_1_1(
                data["capacityProviders"]
            )
        )
    if data.get("totalRunningCount") is not None:
        out["total_running_count"] = data["totalRunningCount"]
    else:
        out["total_running_count"] = 0
    if data.get("totalWithoutDaemonCount") is not None:
        out["total_without_daemon_count"] = data["totalWithoutDaemonCount"]
    else:
        out["total_without_daemon_count"] = 0
    return out
