"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#OrderByElement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.order_by_element_field_name
    import capo_application_discovery_service.types.order_string


class OrderByElement(TypedDict, closed=True):
    field_name: "capo_application_discovery_service.types.order_by_element_field_name.OrderByElementFieldName"
    """<p>The field on which to order.</p>"""
    sort_order: NotRequired[
        "capo_application_discovery_service.types.order_string.orderString"
    ]
    """<p>Ordering direction.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrderByElement) -> dict:
    out: dict = {}
    out["fieldName"] = value["field_name"]
    if "sort_order" in value:
        import capo_application_discovery_service.types.order_string

        out["sortOrder"] = (
            capo_application_discovery_service.types.order_string._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    return out
