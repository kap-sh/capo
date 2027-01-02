"""Generated from Smithy shape ``com.amazonaws.gamelift#InstanceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.instance

InstanceList: TypeAlias = list["capo_gamelift.types.instance.Instance"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceList:
    import capo_gamelift.types.instance

    out: InstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.instance._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> InstanceList:
    import capo_gamelift.types.instance

    out: InstanceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.instance._deserialize_cbor(item))
    return out


def _redact_sensitive(value: InstanceList) -> list[Any]:
    import capo_gamelift.types.instance

    return [capo_gamelift.types.instance._redact_sensitive(item) for item in value]
