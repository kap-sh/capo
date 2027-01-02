"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeIdentityIdFormatResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.id_format_list


class DescribeIdentityIdFormatResult(TypedDict, closed=True):
    statuses: NotRequired["capo_ec2.types.id_format_list.IdFormatList"]
    """<p>Information about the ID format for the resources.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeIdentityIdFormatResult:
    out: DescribeIdentityIdFormatResult = {}  # type: ignore[typeddict-item]
    child_statuses = el.find("statusSet")
    if child_statuses is not None:
        import capo_ec2.types.id_format_list

        out["statuses"] = capo_ec2.types.id_format_list._deserialize_ec2_query(
            child_statuses
        )
    return out
