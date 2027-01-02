"""Generated from Smithy shape ``com.amazonaws.comprehend#EndpointPropertiesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.endpoint_properties

EndpointPropertiesList: TypeAlias = list[
    "capo_comprehend.types.endpoint_properties.EndpointProperties"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EndpointPropertiesList:
    import capo_comprehend.types.endpoint_properties

    out: EndpointPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.endpoint_properties._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EndpointPropertiesList:
    import capo_comprehend.types.endpoint_properties

    out: EndpointPropertiesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.endpoint_properties._deserialize_cbor(item))
    return out
