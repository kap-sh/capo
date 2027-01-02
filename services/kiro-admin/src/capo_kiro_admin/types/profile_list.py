"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ProfileList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.profile

ProfileList: TypeAlias = list["capo_kiro_admin.types.profile.Profile"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ProfileList:
    import capo_kiro_admin.types.profile

    out: ProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.profile._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProfileList:
    import capo_kiro_admin.types.profile

    out: ProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.profile._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ProfileList) -> list[Any]:
    import capo_kiro_admin.types.profile

    return [capo_kiro_admin.types.profile._redact_sensitive(item) for item in value]
