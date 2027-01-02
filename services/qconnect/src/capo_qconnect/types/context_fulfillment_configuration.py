"""Generated from Smithy shape ``com.amazonaws.qconnect#ContextFulfillmentConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError, SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.data_request_fulfillment_configuration


class ContextFulfillmentConfigurationDataRequestFulfillmentConfigurationMember(
    TypedDict, closed=True
):
    dataRequestFulfillmentConfiguration: "capo_qconnect.types.data_request_fulfillment_configuration.DataRequestFulfillmentConfiguration"


ContextFulfillmentConfiguration: TypeAlias = (
    ContextFulfillmentConfigurationDataRequestFulfillmentConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ContextFulfillmentConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContextFulfillmentConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "dataRequestFulfillmentConfiguration" in value:
        import capo_qconnect.types.data_request_fulfillment_configuration

        return {
            "dataRequestFulfillmentConfiguration": capo_qconnect.types.data_request_fulfillment_configuration._serialize_json(
                value["dataRequestFulfillmentConfiguration"]
            )
        }
    else:
        raise SerializationError("ContextFulfillmentConfiguration: no variant present")


def _deserialize_json(data: dict) -> ContextFulfillmentConfiguration:
    if data.get("dataRequestFulfillmentConfiguration") is not None:
        import capo_qconnect.types.data_request_fulfillment_configuration

        return {
            "dataRequestFulfillmentConfiguration": capo_qconnect.types.data_request_fulfillment_configuration._deserialize_json(
                data["dataRequestFulfillmentConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ContextFulfillmentConfiguration: no recognized variant key"
        )
