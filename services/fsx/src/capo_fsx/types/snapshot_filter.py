"""Generated from Smithy shape ``com.amazonaws.fsx#SnapshotFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapshot_filter_name
    import capo_fsx.types.snapshot_filter_values


class SnapshotFilter(TypedDict, closed=True):
    name: NotRequired["capo_fsx.types.snapshot_filter_name.SnapshotFilterName"]
    """<p>The name of the filter to use. You can filter by the <code>file-system-id</code> or by <code>volume-id</code>.</p>"""
    values: NotRequired["capo_fsx.types.snapshot_filter_values.SnapshotFilterValues"]
    """<p>The <code>file-system-id</code> or <code>volume-id</code> that you are filtering for.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapshotFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_fsx.types.snapshot_filter_name

        out["Name"] = capo_fsx.types.snapshot_filter_name._serialize_aws_json_1_1(
            value["name"]
        )
    if "values" in value:
        import capo_fsx.types.snapshot_filter_values

        out["Values"] = capo_fsx.types.snapshot_filter_values._serialize_aws_json_1_1(
            value["values"]
        )
    return out
