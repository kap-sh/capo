"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#AddEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.endpoint_descriptions
    import capo_global_accelerator.types.generic_string


class AddEndpointsResponse(TypedDict, closed=True):
    endpoint_descriptions: NotRequired[
        "capo_global_accelerator.types.endpoint_descriptions.EndpointDescriptions"
    ]
    """<p>The list of endpoint objects.</p>"""
    endpoint_group_arn: NotRequired[
        "capo_global_accelerator.types.generic_string.GenericString"
    ]
    """<p>The Amazon Resource Name (ARN) of the endpoint group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddEndpointsResponse:
    out: AddEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EndpointDescriptions") is not None:
        import capo_global_accelerator.types.endpoint_descriptions

        out["endpoint_descriptions"] = (
            capo_global_accelerator.types.endpoint_descriptions._deserialize_aws_json_1_1(
                data["EndpointDescriptions"]
            )
        )
    if data.get("EndpointGroupArn") is not None:
        out["endpoint_group_arn"] = data["EndpointGroupArn"]
    return out
