"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#WorkflowList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.workflow

WorkflowList: TypeAlias = list["capo_arc_region_switch.types.workflow.Workflow"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: WorkflowList) -> list:
    import capo_arc_region_switch.types.workflow

    out: list = []
    for item in value:
        out.append(capo_arc_region_switch.types.workflow._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> WorkflowList:
    import capo_arc_region_switch.types.workflow

    out: WorkflowList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.workflow._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: WorkflowList) -> list:
    import capo_arc_region_switch.types.workflow

    out: list = []
    for item in value:
        out.append(capo_arc_region_switch.types.workflow._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> WorkflowList:
    import capo_arc_region_switch.types.workflow

    out: WorkflowList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_arc_region_switch.types.workflow._deserialize_cbor(item))
    return out


def _redact_sensitive(value: WorkflowList) -> list[Any]:
    import capo_arc_region_switch.types.workflow

    return [
        capo_arc_region_switch.types.workflow._redact_sensitive(item) for item in value
    ]
