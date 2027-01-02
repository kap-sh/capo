"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeAggregateIdFormatResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.id_format_list


class DescribeAggregateIdFormatResult(TypedDict, closed=True):
    use_long_ids_aggregated: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether all resource types in the Region are configured to use longer IDs. This value is only <code>true</code> if all users are configured to use longer IDs for all resources types in the Region.</p>"""
    statuses: NotRequired["capo_ec2.types.id_format_list.IdFormatList"]
    """<p>Information about each resource's ID format.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeAggregateIdFormatResult:
    out: DescribeAggregateIdFormatResult = {}  # type: ignore[typeddict-item]
    child_use_long_ids_aggregated = el.find("useLongIdsAggregated")
    if child_use_long_ids_aggregated is not None:
        out["use_long_ids_aggregated"] = (
            child_use_long_ids_aggregated.text or ""
        ).lower() == "true"
    child_statuses = el.find("statusSet")
    if child_statuses is not None:
        import capo_ec2.types.id_format_list

        out["statuses"] = capo_ec2.types.id_format_list._deserialize_ec2_query(
            child_statuses
        )
    return out
