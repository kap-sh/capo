"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#PlanWarnings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.resource_warning

PlanWarnings: TypeAlias = list[
    "capo_arc_region_switch.types.resource_warning.ResourceWarning"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PlanWarnings:
    import capo_arc_region_switch.types.resource_warning

    out: PlanWarnings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.resource_warning._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PlanWarnings:
    import capo_arc_region_switch.types.resource_warning

    out: PlanWarnings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.resource_warning._deserialize_cbor(item)
        )
    return out
