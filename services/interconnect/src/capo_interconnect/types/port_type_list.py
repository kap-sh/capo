"""Generated from Smithy shape ``com.amazonaws.interconnect#PortTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_interconnect.types.port_type

PortTypeList: TypeAlias = list["capo_interconnect.types.port_type.PortType"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PortTypeList) -> list:
    return list(value)


def deserialize_aws_json_1_0(data: list) -> PortTypeList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PortTypeList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> PortTypeList:
    return [item for item in data if item is not None]
