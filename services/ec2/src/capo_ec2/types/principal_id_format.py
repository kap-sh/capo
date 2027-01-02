"""Generated from Smithy shape ``com.amazonaws.ec2#PrincipalIdFormat``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.id_format_list
    import capo_ec2.types.string


class PrincipalIdFormat(TypedDict, closed=True):
    arn: NotRequired["capo_ec2.types.string.String"]
    """<p>PrincipalIdFormatARN description</p>"""
    statuses: NotRequired["capo_ec2.types.id_format_list.IdFormatList"]
    """<p>PrincipalIdFormatStatuses description</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PrincipalIdFormat:
    out: PrincipalIdFormat = {}  # type: ignore[typeddict-item]
    child_arn = el.find("arn")
    if child_arn is not None:
        out["arn"] = str(child_arn.text or "")
    child_statuses = el.find("statusSet")
    if child_statuses is not None:
        import capo_ec2.types.id_format_list

        out["statuses"] = capo_ec2.types.id_format_list._deserialize_ec2_query(
            child_statuses
        )
    return out
