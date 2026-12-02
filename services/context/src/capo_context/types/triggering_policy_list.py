"""Generated from Smithy shape ``com.amazonaws.context#TriggeringPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.triggering_policy

TriggeringPolicyList: TypeAlias = list[
    "capo_context.types.triggering_policy.TriggeringPolicy"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TriggeringPolicyList) -> list:
    import capo_context.types.triggering_policy

    out: list = []
    for item in value:
        out.append(capo_context.types.triggering_policy.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> TriggeringPolicyList:
    import capo_context.types.triggering_policy

    out: TriggeringPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.triggering_policy.deserialize_cbor(item))
    return out
