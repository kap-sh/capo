"""Generated from Smithy shape ``com.amazonaws.invoicing#Entity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string
    import capo_invoicing.types.billing_entity


class Entity(TypedDict, closed=True):
    invoicing_entity: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p>The name of the entity that issues the Amazon Web Services invoice.</p>"""
    billing_entity: NotRequired["capo_invoicing.types.billing_entity.BillingEntity"]
    """<p>Helps you identify whether your invoices are for Amazon Web Services Marketplace or for purchases of other Amazon Web Services services.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Entity:
    out: Entity = {}  # type: ignore[typeddict-item]
    if data.get("InvoicingEntity") is not None:
        out["invoicing_entity"] = data["InvoicingEntity"]
    if data.get("BillingEntity") is not None:
        import capo_invoicing.types.billing_entity

        out["billing_entity"] = (
            capo_invoicing.types.billing_entity._deserialize_aws_json_1_0(
                data["BillingEntity"]
            )
        )
    return out
