"""Generated from Smithy shape ``com.amazonaws.mailmanager#TrafficPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.traffic_policy

TrafficPolicyList: TypeAlias = list[
    "capo_mailmanager.types.traffic_policy.TrafficPolicy"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TrafficPolicyList:
    import capo_mailmanager.types.traffic_policy

    out: TrafficPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mailmanager.types.traffic_policy._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TrafficPolicyList:
    import capo_mailmanager.types.traffic_policy

    out: TrafficPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.traffic_policy._deserialize_cbor(item))
    return out
