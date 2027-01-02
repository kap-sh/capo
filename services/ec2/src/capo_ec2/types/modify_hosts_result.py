"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyHostsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.response_host_id_list
    import capo_ec2.types.unsuccessful_item_list


class ModifyHostsResult(TypedDict, closed=True):
    successful: NotRequired["capo_ec2.types.response_host_id_list.ResponseHostIdList"]
    """<p>The IDs of the Dedicated Hosts that were successfully modified.</p>"""
    unsuccessful: NotRequired[
        "capo_ec2.types.unsuccessful_item_list.UnsuccessfulItemList"
    ]
    """<p>The IDs of the Dedicated Hosts that could not be modified. Check whether the setting you requested can be used.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyHostsResult:
    out: ModifyHostsResult = {}  # type: ignore[typeddict-item]
    child_successful = el.find("successful")
    if child_successful is not None:
        import capo_ec2.types.response_host_id_list

        out["successful"] = capo_ec2.types.response_host_id_list._deserialize_ec2_query(
            child_successful
        )
    child_unsuccessful = el.find("unsuccessful")
    if child_unsuccessful is not None:
        import capo_ec2.types.unsuccessful_item_list

        out["unsuccessful"] = (
            capo_ec2.types.unsuccessful_item_list._deserialize_ec2_query(
                child_unsuccessful
            )
        )
    return out
