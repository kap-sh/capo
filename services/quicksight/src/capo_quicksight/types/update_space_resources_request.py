"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateSpaceResourcesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.public_space_id
    import capo_quicksight.types.space_resource_operations


class UpdateSpaceResourcesRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the space.</p>"""
    space_id: "capo_quicksight.types.public_space_id.PublicSpaceId"
    """<p>The ID of the space that you want to update resources for.</p>"""
    add_resources: NotRequired[
        "capo_quicksight.types.space_resource_operations.SpaceResourceOperations"
    ]
    """<p>A list of resources to add to the space.</p>"""
    remove_resources: NotRequired[
        "capo_quicksight.types.space_resource_operations.SpaceResourceOperations"
    ]
    """<p>A list of resources to remove from the space.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSpaceResourcesRequest) -> dict:
    out: dict = {}
    if "add_resources" in value:
        import capo_quicksight.types.space_resource_operations

        out["AddResources"] = (
            capo_quicksight.types.space_resource_operations._serialize_json(
                value["add_resources"]
            )
        )
    if "remove_resources" in value:
        import capo_quicksight.types.space_resource_operations

        out["RemoveResources"] = (
            capo_quicksight.types.space_resource_operations._serialize_json(
                value["remove_resources"]
            )
        )
    return out
