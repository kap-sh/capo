"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#UpdateDestinationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.delivery_destination_arn
    import capo_iot_managed_integrations.types.delivery_destination_role_arn
    import capo_iot_managed_integrations.types.delivery_destination_type
    import capo_iot_managed_integrations.types.destination_description
    import capo_iot_managed_integrations.types.destination_name


class UpdateDestinationRequest(TypedDict, closed=True):
    name: "capo_iot_managed_integrations.types.destination_name.DestinationName"
    """<p>The name of the customer-managed destination.</p>"""
    delivery_destination_arn: NotRequired[
        "capo_iot_managed_integrations.types.delivery_destination_arn.DeliveryDestinationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the customer-managed destination.</p>"""
    delivery_destination_type: NotRequired[
        "capo_iot_managed_integrations.types.delivery_destination_type.DeliveryDestinationType"
    ]
    """<p>The destination type for the customer-managed destination.</p>"""
    role_arn: NotRequired[
        "capo_iot_managed_integrations.types.delivery_destination_role_arn.DeliveryDestinationRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the delivery destination role.</p>"""
    description: NotRequired[
        "capo_iot_managed_integrations.types.destination_description.DestinationDescription"
    ]
    """<p>The description of the customer-managed destination.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateDestinationRequest) -> dict:
    out: dict = {}
    if "delivery_destination_arn" in value:
        out["DeliveryDestinationArn"] = value["delivery_destination_arn"]
    if "delivery_destination_type" in value:
        import capo_iot_managed_integrations.types.delivery_destination_type

        out["DeliveryDestinationType"] = (
            capo_iot_managed_integrations.types.delivery_destination_type._serialize_json(
                value["delivery_destination_type"]
            )
        )
    if "role_arn" in value:
        out["RoleArn"] = value["role_arn"]
    if "description" in value:
        out["Description"] = value["description"]
    return out
