"""Generated from Smithy shape ``com.amazonaws.pinpoint#CustomDeliveryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.list_of__endpoint_types_element


class CustomDeliveryConfiguration(TypedDict, closed=True):
    delivery_uri: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The destination to send the campaign or treatment to. This value can be one of the following:</p> <ul><li><p>The name or Amazon Resource Name (ARN) of an AWS Lambda function to invoke to handle delivery of the campaign or treatment.</p></li> <li><p>The URL for a web application or service that supports HTTPS and can receive the message. The URL has to be a full URL, including the HTTPS protocol.</p></li></ul>"""
    endpoint_types: NotRequired[
        "capo_pinpoint.types.list_of__endpoint_types_element.ListOf__EndpointTypesElement"
    ]
    """<p>The types of endpoints to send the campaign or treatment to. Each valid value maps to a type of channel that you can associate with an endpoint by using the ChannelType property of an endpoint.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomDeliveryConfiguration) -> dict:
    out: dict = {}
    if "delivery_uri" in value:
        out["DeliveryUri"] = value["delivery_uri"]
    if "endpoint_types" in value:
        import capo_pinpoint.types.list_of__endpoint_types_element

        out["EndpointTypes"] = (
            capo_pinpoint.types.list_of__endpoint_types_element._serialize_json(
                value["endpoint_types"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CustomDeliveryConfiguration:
    out: CustomDeliveryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DeliveryUri") is not None:
        out["delivery_uri"] = data["DeliveryUri"]
    if data.get("EndpointTypes") is not None:
        import capo_pinpoint.types.list_of__endpoint_types_element

        out["endpoint_types"] = (
            capo_pinpoint.types.list_of__endpoint_types_element._deserialize_json(
                data["EndpointTypes"]
            )
        )
    return out
