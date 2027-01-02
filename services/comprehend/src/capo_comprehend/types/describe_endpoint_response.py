"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.endpoint_properties


class DescribeEndpointResponse(TypedDict, closed=True):
    endpoint_properties: NotRequired[
        "capo_comprehend.types.endpoint_properties.EndpointProperties"
    ]
    """<p>Describes information associated with the specific endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEndpointResponse:
    out: DescribeEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointProperties") is not None:
        import capo_comprehend.types.endpoint_properties

        out["endpoint_properties"] = (
            capo_comprehend.types.endpoint_properties._deserialize_aws_json_1_1(
                data["EndpointProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeEndpointResponse:
    out: DescribeEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointProperties") is not None:
        import capo_comprehend.types.endpoint_properties

        out["endpoint_properties"] = (
            capo_comprehend.types.endpoint_properties._deserialize_cbor(
                data["EndpointProperties"]
            )
        )
    return out
