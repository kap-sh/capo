"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteFleetsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.delete_fleet_error_set
    import capo_ec2.types.delete_fleet_success_set


class DeleteFleetsResult(TypedDict, closed=True):
    successful_fleet_deletions: NotRequired[
        "capo_ec2.types.delete_fleet_success_set.DeleteFleetSuccessSet"
    ]
    """<p>Information about the EC2 Fleets that are successfully deleted.</p>"""
    unsuccessful_fleet_deletions: NotRequired[
        "capo_ec2.types.delete_fleet_error_set.DeleteFleetErrorSet"
    ]
    """<p>Information about the EC2 Fleets that are not successfully deleted.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteFleetsResult:
    out: DeleteFleetsResult = {}  # type: ignore[typeddict-item]
    child_successful_fleet_deletions = el.find("successfulFleetDeletionSet")
    if child_successful_fleet_deletions is not None:
        import capo_ec2.types.delete_fleet_success_set

        out["successful_fleet_deletions"] = (
            capo_ec2.types.delete_fleet_success_set._deserialize_ec2_query(
                child_successful_fleet_deletions
            )
        )
    child_unsuccessful_fleet_deletions = el.find("unsuccessfulFleetDeletionSet")
    if child_unsuccessful_fleet_deletions is not None:
        import capo_ec2.types.delete_fleet_error_set

        out["unsuccessful_fleet_deletions"] = (
            capo_ec2.types.delete_fleet_error_set._deserialize_ec2_query(
                child_unsuccessful_fleet_deletions
            )
        )
    return out
