"""Generated from Smithy shape ``com.amazonaws.ecs#ListDaemonDeploymentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.daemon_deployment_summary_list
    import capo_ecs.types.string


class ListDaemonDeploymentsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListDaemonDeployments</code> request. When the results of a <code>ListDaemonDeployments</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results.</p>"""
    daemon_deployments: NotRequired[
        "capo_ecs.types.daemon_deployment_summary_list.DaemonDeploymentSummaryList"
    ]
    """<p>The list of daemon deployment summaries.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDaemonDeploymentsResponse:
    out: ListDaemonDeploymentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("daemonDeployments") is not None:
        import capo_ecs.types.daemon_deployment_summary_list

        out["daemon_deployments"] = (
            capo_ecs.types.daemon_deployment_summary_list._deserialize_aws_json_1_1(
                data["daemonDeployments"]
            )
        )
    return out
