"""Generated from Smithy shape ``com.amazonaws.transfer#WebAppVpcEndpointIpAddressType``."""

from typing import Literal, TypeAlias

WebAppVpcEndpointIpAddressType: TypeAlias = Literal[
    "IPV4",
    "DUALSTACK",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WebAppVpcEndpointIpAddressType) -> str:
    return value
