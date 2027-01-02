"""Generated from Smithy shape ``com.amazonaws.billingconductor#AssociateResourceResponseElement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billingconductor.types.associate_resource_error
    import capo_billingconductor.types.custom_line_item_association_element


class AssociateResourceResponseElement(TypedDict, closed=True):
    arn: NotRequired[
        "capo_billingconductor.types.custom_line_item_association_element.CustomLineItemAssociationElement"
    ]
    """<p>The resource ARN that was associated to the custom line item.</p>"""
    error: NotRequired[
        "capo_billingconductor.types.associate_resource_error.AssociateResourceError"
    ]
    """<p>An <code>AssociateResourceError</code> that will populate if the resource association fails.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateResourceResponseElement:
    out: AssociateResourceResponseElement = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Error") is not None:
        import capo_billingconductor.types.associate_resource_error

        out["error"] = (
            capo_billingconductor.types.associate_resource_error._deserialize_json(
                data["Error"]
            )
        )
    return out
