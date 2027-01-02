"""Generated from Smithy shape ``com.amazonaws.ec2#MonitorInstancesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.instance_id_string_list
    import capo_ec2.types.metric_category_id_list


class MonitorInstancesRequest(TypedDict, closed=True):
    instance_ids: NotRequired[
        "capo_ec2.types.instance_id_string_list.InstanceIdStringList"
    ]
    """<p>The IDs of the instances.</p>"""
    metric_category_ids: NotRequired[
        "capo_ec2.types.metric_category_id_list.MetricCategoryIdList"
    ]
    """<p>The IDs of the metric categories to associate with the instances. The specified metric categories are added to any metric categories that are already associated with the instances.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the operation, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: MonitorInstancesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "instance_ids" in value:
        import capo_ec2.types.instance_id_string_list

        capo_ec2.types.instance_id_string_list._serialize_ec2_query(
            value["instance_ids"], pairs, f"{key_prefix}InstanceId"
        )
    if "metric_category_ids" in value:
        import capo_ec2.types.metric_category_id_list

        capo_ec2.types.metric_category_id_list._serialize_ec2_query(
            value["metric_category_ids"], pairs, f"{key_prefix}MetricCategoryId"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
