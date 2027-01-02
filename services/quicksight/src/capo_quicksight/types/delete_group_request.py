"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.group_name
    import capo_quicksight.types.namespace


class DeleteGroupRequest(TypedDict, closed=True):
    group_name: "capo_quicksight.types.group_name.GroupName"
    """<p>The name of the group that you want to delete.</p>"""
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID for the Amazon Web Services account that the group is in. Currently, you use the ID for the Amazon Web Services account that contains your Amazon Quick Sight account.</p>"""
    namespace: "capo_quicksight.types.namespace.Namespace"
    """<p>The namespace of the group that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteGroupRequest) -> dict:
    out: dict = {}
    return out
