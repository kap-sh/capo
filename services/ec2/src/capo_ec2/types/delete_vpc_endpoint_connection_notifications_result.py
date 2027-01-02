"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVpcEndpointConnectionNotificationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.unsuccessful_item_set


class DeleteVpcEndpointConnectionNotificationsResult(TypedDict, closed=True):
    unsuccessful: NotRequired[
        "capo_ec2.types.unsuccessful_item_set.UnsuccessfulItemSet"
    ]
    """<p>Information about the notifications that could not be deleted successfully.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DeleteVpcEndpointConnectionNotificationsResult:
    out: DeleteVpcEndpointConnectionNotificationsResult = {}  # type: ignore[typeddict-item]
    child_unsuccessful = el.find("unsuccessful")
    if child_unsuccessful is not None:
        import capo_ec2.types.unsuccessful_item_set

        out["unsuccessful"] = (
            capo_ec2.types.unsuccessful_item_set._deserialize_ec2_query(
                child_unsuccessful
            )
        )
    return out
