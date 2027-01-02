"""Generated from Smithy shape ``com.amazonaws.appstream#EntitlementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.entitlement

EntitlementList: TypeAlias = list["capo_appstream.types.entitlement.Entitlement"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EntitlementList:
    import capo_appstream.types.entitlement

    out: EntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.entitlement._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> EntitlementList:
    import capo_appstream.types.entitlement

    out: EntitlementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appstream.types.entitlement._deserialize_cbor(item))
    return out
