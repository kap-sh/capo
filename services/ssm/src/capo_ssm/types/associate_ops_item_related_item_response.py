"""Generated from Smithy shape ``com.amazonaws.ssm#AssociateOpsItemRelatedItemResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.ops_item_related_item_association_id


class AssociateOpsItemRelatedItemResponse(TypedDict, closed=True):
    association_id: NotRequired[
        "capo_ssm.types.ops_item_related_item_association_id.OpsItemRelatedItemAssociationId"
    ]
    """<p>The association ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateOpsItemRelatedItemResponse:
    out: AssociateOpsItemRelatedItemResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociationId") is not None:
        out["association_id"] = data["AssociationId"]
    return out
