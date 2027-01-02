"""Generated from Smithy shape ``com.amazonaws.fms#ThirdPartyFirewall``."""

from typing import Literal, TypeAlias

ThirdPartyFirewall: TypeAlias = Literal[
    "PALO_ALTO_NETWORKS_CLOUD_NGFW",
    "FORTIGATE_CLOUD_NATIVE_FIREWALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ThirdPartyFirewall) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ThirdPartyFirewall) -> str:
    return value
