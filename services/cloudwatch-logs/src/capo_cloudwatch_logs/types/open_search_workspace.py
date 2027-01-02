"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#OpenSearchWorkspace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.open_search_resource_status
    import capo_cloudwatch_logs.types.open_search_workspace_id


class OpenSearchWorkspace(TypedDict, closed=True):
    workspace_id: NotRequired[
        "capo_cloudwatch_logs.types.open_search_workspace_id.OpenSearchWorkspaceId"
    ]
    """<p>The ID of this workspace.</p>"""
    status: NotRequired[
        "capo_cloudwatch_logs.types.open_search_resource_status.OpenSearchResourceStatus"
    ]
    """<p>This structure contains information about the status of an OpenSearch Service resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OpenSearchWorkspace:
    out: OpenSearchWorkspace = {}  # type: ignore[typeddict-item]
    if data.get("workspaceId") is not None:
        out["workspace_id"] = data["workspaceId"]
    if data.get("status") is not None:
        import capo_cloudwatch_logs.types.open_search_resource_status

        out["status"] = (
            capo_cloudwatch_logs.types.open_search_resource_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    return out
