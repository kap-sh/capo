"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeExportImageTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.describe_export_image_tasks_max_results
    import capo_ec2.types.export_image_task_id_list
    import capo_ec2.types.filter_list
    import capo_ec2.types.next_token


class DescribeExportImageTasksRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>Filter tasks using the <code>task-state</code> filter and one of the following values: <code>active</code>, <code>completed</code>, <code>deleting</code>, or <code>deleted</code>.</p>"""
    export_image_task_ids: NotRequired[
        "capo_ec2.types.export_image_task_id_list.ExportImageTaskIdList"
    ]
    """<p>The IDs of the export image tasks.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_export_image_tasks_max_results.DescribeExportImageTasksMaxResults"
    ]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>A token that indicates the next page of results.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeExportImageTasksRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "export_image_task_ids" in value:
        import capo_ec2.types.export_image_task_id_list

        capo_ec2.types.export_image_task_id_list._serialize_ec2_query(
            value["export_image_task_ids"], pairs, f"{key_prefix}ExportImageTaskId"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
