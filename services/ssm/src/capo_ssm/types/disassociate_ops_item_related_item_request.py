"""Generated from Smithy shape ``com.amazonaws.ssm#DisassociateOpsItemRelatedItemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_id
    import capo_ssm.types.ops_item_related_item_association_id


class DisassociateOpsItemRelatedItemRequest(TypedDict, closed=True):
    ops_item_id: "capo_ssm.types.ops_item_id.OpsItemId"
    """<p>The ID of the OpsItem for which you want to delete an association between the OpsItem and a related item.</p>"""
    association_id: "capo_ssm.types.ops_item_related_item_association_id.OpsItemRelatedItemAssociationId"
    """<p>The ID of the association for which you want to delete an association between the OpsItem and a related item.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateOpsItemRelatedItemRequest) -> dict:
    out: dict = {}
    out["OpsItemId"] = value["ops_item_id"]
    out["AssociationId"] = value["association_id"]
    return out
