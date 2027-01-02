"""Generated from Smithy shape ``com.amazonaws.directconnect#RouteList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.route

RouteList: TypeAlias = list["capo_direct_connect.types.route.Route"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RouteList:
    import capo_direct_connect.types.route

    out: RouteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.route._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RouteList:
    import capo_direct_connect.types.route

    out: RouteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_direct_connect.types.route._deserialize_cbor(item))
    return out
