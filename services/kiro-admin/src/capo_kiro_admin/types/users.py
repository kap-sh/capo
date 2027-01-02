"""Generated from Smithy shape ``com.amazonaws.kiroadmin#Users``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.user

Users: TypeAlias = list["capo_kiro_admin.types.user.User"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> Users:
    import capo_kiro_admin.types.user

    out: Users = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.user._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Users:
    import capo_kiro_admin.types.user

    out: Users = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kiro_admin.types.user._deserialize_cbor(item))
    return out


def _redact_sensitive(value: Users) -> list[Any]:
    import capo_kiro_admin.types.user

    return [capo_kiro_admin.types.user._redact_sensitive(item) for item in value]
