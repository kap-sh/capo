"""Generated from Smithy shape ``com.amazonaws.fms#Routes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.route

Routes: TypeAlias = list["capo_fms.types.route.Route"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Routes:
    import capo_fms.types.route

    out: Routes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.route._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Routes:
    import capo_fms.types.route

    out: Routes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.route._deserialize_cbor(item))
    return out
