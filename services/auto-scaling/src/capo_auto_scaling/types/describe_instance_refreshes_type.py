"""Generated from Smithy shape ``com.amazonaws.autoscaling#DescribeInstanceRefreshesType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.instance_refresh_ids
    import capo_auto_scaling.types.max_records
    import capo_auto_scaling.types.xml_string
    import capo_auto_scaling.types.xml_string_max_len255


class DescribeInstanceRefreshesType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    instance_refresh_ids: NotRequired[
        "capo_auto_scaling.types.instance_refresh_ids.InstanceRefreshIds"
    ]
    """<p>One or more instance refresh IDs.</p>"""
    next_token: NotRequired["capo_auto_scaling.types.xml_string.XmlString"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""
    max_records: NotRequired["capo_auto_scaling.types.max_records.MaxRecords"]
    """<p>The maximum number of items to return with this call. The default value is <code>50</code> and the maximum value is <code>100</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeInstanceRefreshesType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "instance_refresh_ids" in value:
        import capo_auto_scaling.types.instance_refresh_ids

        capo_auto_scaling.types.instance_refresh_ids._serialize_query(
            value["instance_refresh_ids"], pairs, f"{key_prefix}InstanceRefreshIds"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_records" in value:
        pairs.append((f"{key_prefix}MaxRecords", str(value["max_records"])))
