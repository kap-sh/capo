"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_resource_groups.types.group_filter_name
    import capo_resource_groups.types.group_filter_values


class GroupFilter(TypedDict, closed=True):
    name: "capo_resource_groups.types.group_filter_name.GroupFilterName"
    """<p>The name of the filter. Filter names are case-sensitive.</p>"""
    values: "capo_resource_groups.types.group_filter_values.GroupFilterValues"
    """<p>One or more filter values. Allowed filter values vary by group filter name, and are case-sensitive.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GroupFilter) -> dict:
    out: dict = {}
    import capo_resource_groups.types.group_filter_name

    out["Name"] = capo_resource_groups.types.group_filter_name._serialize_json(
        value["name"]
    )
    import capo_resource_groups.types.group_filter_values

    out["Values"] = capo_resource_groups.types.group_filter_values._serialize_json(
        value["values"]
    )
    return out
