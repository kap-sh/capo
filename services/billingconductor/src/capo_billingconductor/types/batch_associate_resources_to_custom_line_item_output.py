"""Generated from Smithy shape ``com.amazonaws.billingconductor#BatchAssociateResourcesToCustomLineItemOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.associate_resources_response_list


class BatchAssociateResourcesToCustomLineItemOutput(TypedDict, closed=True):
    successfully_associated_resources: NotRequired[
        "capo_billingconductor.types.associate_resources_response_list.AssociateResourcesResponseList"
    ]
    """<p> A list of <code>AssociateResourceResponseElement</code> for each resource that's been associated to a percentage custom line item successfully. </p>"""
    failed_associated_resources: NotRequired[
        "capo_billingconductor.types.associate_resources_response_list.AssociateResourcesResponseList"
    ]
    """<p> A list of <code>AssociateResourceResponseElement</code> for each resource that failed association to a percentage custom line item. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchAssociateResourcesToCustomLineItemOutput:
    out: BatchAssociateResourcesToCustomLineItemOutput = {}  # type: ignore[typeddict-item]
    if data.get("SuccessfullyAssociatedResources") is not None:
        import capo_billingconductor.types.associate_resources_response_list

        out["successfully_associated_resources"] = (
            capo_billingconductor.types.associate_resources_response_list._deserialize_json(
                data["SuccessfullyAssociatedResources"]
            )
        )
    if data.get("FailedAssociatedResources") is not None:
        import capo_billingconductor.types.associate_resources_response_list

        out["failed_associated_resources"] = (
            capo_billingconductor.types.associate_resources_response_list._deserialize_json(
                data["FailedAssociatedResources"]
            )
        )
    return out
