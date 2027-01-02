"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#Steps``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.step

Steps: TypeAlias = list["capo_arc_region_switch.types.step.Step"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Steps) -> list:
    import capo_arc_region_switch.types.step

    out: list = []
    for item in value:
        out.append(capo_arc_region_switch.types.step._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> Steps:
    import capo_arc_region_switch.types.step

    out: Steps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_arc_region_switch.types.step._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Steps) -> list:
    import capo_arc_region_switch.types.step

    out: list = []
    for item in value:
        out.append(capo_arc_region_switch.types.step._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> Steps:
    import capo_arc_region_switch.types.step

    out: Steps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_arc_region_switch.types.step._deserialize_cbor(item))
    return out


def _redact_sensitive(value: Steps) -> list[Any]:
    import capo_arc_region_switch.types.step

    return [capo_arc_region_switch.types.step._redact_sensitive(item) for item in value]
