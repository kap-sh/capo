"""Generated from Smithy shape ``com.amazonaws.codedeploy#LifecycleEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codedeploy.types.lifecycle_event

LifecycleEventList: TypeAlias = list[
    "capo_codedeploy.types.lifecycle_event.LifecycleEvent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LifecycleEventList:
    import capo_codedeploy.types.lifecycle_event

    out: LifecycleEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codedeploy.types.lifecycle_event._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LifecycleEventList:
    import capo_codedeploy.types.lifecycle_event

    out: LifecycleEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codedeploy.types.lifecycle_event._deserialize_cbor(item))
    return out
