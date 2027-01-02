"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#MetaData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.attribute_name
    import capo_iot_managed_integrations.types.attribute_value

MetaData: TypeAlias = dict[
    "capo_iot_managed_integrations.types.attribute_name.AttributeName",
    "capo_iot_managed_integrations.types.attribute_value.AttributeValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MetaData) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> MetaData:
    out: MetaData = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
