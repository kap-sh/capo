"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#TriggerConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.trigger_condition

TriggerConditionList: TypeAlias = list[
    "capo_arc_region_switch.types.trigger_condition.TriggerCondition"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TriggerConditionList) -> list:
    import capo_arc_region_switch.types.trigger_condition

    out: list = []
    for item in value:
        out.append(
            capo_arc_region_switch.types.trigger_condition._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> TriggerConditionList:
    import capo_arc_region_switch.types.trigger_condition

    out: TriggerConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.trigger_condition._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TriggerConditionList) -> list:
    import capo_arc_region_switch.types.trigger_condition

    out: list = []
    for item in value:
        out.append(capo_arc_region_switch.types.trigger_condition._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> TriggerConditionList:
    import capo_arc_region_switch.types.trigger_condition

    out: TriggerConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.trigger_condition._deserialize_cbor(item)
        )
    return out
