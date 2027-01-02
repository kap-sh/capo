"""Generated from Smithy shape ``com.amazonaws.route53domains#GlueIpList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route_53_domains.types.glue_ip

GlueIpList: TypeAlias = list["capo_route_53_domains.types.glue_ip.GlueIp"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlueIpList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> GlueIpList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GlueIpList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> GlueIpList:
    return [item for item in data if item is not None]
