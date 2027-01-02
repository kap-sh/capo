"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#RemoveEndpointsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.endpoint_identifiers
    import capo_global_accelerator.types.generic_string


class RemoveEndpointsRequest(TypedDict, closed=True):
    endpoint_identifiers: (
        "capo_global_accelerator.types.endpoint_identifiers.EndpointIdentifiers"
    )
    """<p>The identifiers of the endpoints that you want to remove.</p>"""
    endpoint_group_arn: "capo_global_accelerator.types.generic_string.GenericString"
    """<p>The Amazon Resource Name (ARN) of the endpoint group.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoveEndpointsRequest) -> dict:
    out: dict = {}
    import capo_global_accelerator.types.endpoint_identifiers

    out["EndpointIdentifiers"] = (
        capo_global_accelerator.types.endpoint_identifiers._serialize_aws_json_1_1(
            value["endpoint_identifiers"]
        )
    )
    out["EndpointGroupArn"] = value["endpoint_group_arn"]
    return out
