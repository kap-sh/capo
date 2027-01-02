"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteRoleCustomPermissionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.namespace
    import capo_quicksight.types.role


class DeleteRoleCustomPermissionRequest(TypedDict, closed=True):
    role: "capo_quicksight.types.role.Role"
    """<p>The role that you want to remove permissions from.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account.</p>"""
    namespace: "capo_quicksight.types.namespace.Namespace"
    """<p>The namespace that includes the role.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRoleCustomPermissionRequest) -> dict:
    out: dict = {}
    return out
