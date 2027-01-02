"""Generated from Smithy shape ``com.amazonaws.billingconductor#BatchDisassociateResourcesFromCustomLineItemOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.disassociate_resources_response_list


class BatchDisassociateResourcesFromCustomLineItemOutput(TypedDict, closed=True):
    successfully_disassociated_resources: NotRequired[
        "capo_billingconductor.types.disassociate_resources_response_list.DisassociateResourcesResponseList"
    ]
    """<p> A list of <code>DisassociateResourceResponseElement</code> for each resource that's been disassociated from a percentage custom line item successfully. </p>"""
    failed_disassociated_resources: NotRequired[
        "capo_billingconductor.types.disassociate_resources_response_list.DisassociateResourcesResponseList"
    ]
    """<p> A list of <code>DisassociateResourceResponseElement</code> for each resource that failed disassociation from a percentage custom line item. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDisassociateResourcesFromCustomLineItemOutput:
    out: BatchDisassociateResourcesFromCustomLineItemOutput = {}  # type: ignore[typeddict-item]
    if data.get("SuccessfullyDisassociatedResources") is not None:
        import capo_billingconductor.types.disassociate_resources_response_list

        out["successfully_disassociated_resources"] = (
            capo_billingconductor.types.disassociate_resources_response_list._deserialize_json(
                data["SuccessfullyDisassociatedResources"]
            )
        )
    if data.get("FailedDisassociatedResources") is not None:
        import capo_billingconductor.types.disassociate_resources_response_list

        out["failed_disassociated_resources"] = (
            capo_billingconductor.types.disassociate_resources_response_list._deserialize_json(
                data["FailedDisassociatedResources"]
            )
        )
    return out
