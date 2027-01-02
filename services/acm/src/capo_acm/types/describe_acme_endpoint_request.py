"""Generated from Smithy shape ``com.amazonaws.acm#DescribeAcmeEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_endpoint_arn


class DescribeAcmeEndpointRequest(TypedDict, closed=True):
    acme_endpoint_arn: "capo_acm.types.acme_endpoint_arn.AcmeEndpointArn"
    """<p>The Amazon Resource Name (ARN) of the ACME endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeAcmeEndpointRequest) -> dict:
    out: dict = {}
    out["AcmeEndpointArn"] = value["acme_endpoint_arn"]
    return out
