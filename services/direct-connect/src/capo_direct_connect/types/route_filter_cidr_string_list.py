"""Generated from Smithy shape ``com.amazonaws.directconnect#RouteFilterCidrStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.route_filter_cidr_string

RouteFilterCidrStringList: TypeAlias = list[
    "capo_direct_connect.types.route_filter_cidr_string.RouteFilterCidrString"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RouteFilterCidrStringList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RouteFilterCidrStringList) -> list:
    return list(value)
