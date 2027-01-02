"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DestinationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.delivery_destination_arn
    import capo_iot_managed_integrations.types.delivery_destination_role_arn
    import capo_iot_managed_integrations.types.delivery_destination_type
    import capo_iot_managed_integrations.types.destination_description
    import capo_iot_managed_integrations.types.destination_name


class DestinationSummary(TypedDict, closed=True):
    description: NotRequired[
        "capo_iot_managed_integrations.types.destination_description.DestinationDescription"
    ]
    """<p>The description of the customer-managed destination.</p>"""
    delivery_destination_arn: NotRequired[
        "capo_iot_managed_integrations.types.delivery_destination_arn.DeliveryDestinationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the customer-managed destination.</p>"""
    delivery_destination_type: NotRequired[
        "capo_iot_managed_integrations.types.delivery_destination_type.DeliveryDestinationType"
    ]
    """<p>The destination type for the customer-managed destination.</p>"""
    name: NotRequired[
        "capo_iot_managed_integrations.types.destination_name.DestinationName"
    ]
    """<p>The name of the customer-managed destination.</p>"""
    role_arn: NotRequired[
        "capo_iot_managed_integrations.types.delivery_destination_role_arn.DeliveryDestinationRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the delivery destination.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DestinationSummary:
    out: DestinationSummary = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("DeliveryDestinationArn") is not None:
        out["delivery_destination_arn"] = data["DeliveryDestinationArn"]
    if data.get("DeliveryDestinationType") is not None:
        import capo_iot_managed_integrations.types.delivery_destination_type

        out["delivery_destination_type"] = (
            capo_iot_managed_integrations.types.delivery_destination_type._deserialize_json(
                data["DeliveryDestinationType"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
