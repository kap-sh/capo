"""Generated from Smithy shape ``com.amazonaws.ec2#PrefixList``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.value_string_list


class PrefixList(TypedDict, closed=True):
    cidrs: NotRequired["capo_ec2.types.value_string_list.ValueStringList"]
    """<p>The IP address range of the Amazon Web Services service.</p>"""
    prefix_list_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the prefix.</p>"""
    prefix_list_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the prefix.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PrefixList:
    out: PrefixList = {}  # type: ignore[typeddict-item]
    child_cidrs = el.find("cidrSet")
    if child_cidrs is not None:
        import capo_ec2.types.value_string_list

        out["cidrs"] = capo_ec2.types.value_string_list._deserialize_ec2_query(
            child_cidrs
        )
    child_prefix_list_id = el.find("prefixListId")
    if child_prefix_list_id is not None:
        out["prefix_list_id"] = str(child_prefix_list_id.text or "")
    child_prefix_list_name = el.find("prefixListName")
    if child_prefix_list_name is not None:
        out["prefix_list_name"] = str(child_prefix_list_name.text or "")
    return out
