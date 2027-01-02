"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#KubernetesScalingApps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.kubernetes_scaling_application

KubernetesScalingApps: TypeAlias = list[
    "capo_arc_region_switch.types.kubernetes_scaling_application.KubernetesScalingApplication"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KubernetesScalingApps) -> list:
    import capo_arc_region_switch.types.kubernetes_scaling_application

    out: list = []
    for item in value:
        out.append(
            capo_arc_region_switch.types.kubernetes_scaling_application._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> KubernetesScalingApps:
    import capo_arc_region_switch.types.kubernetes_scaling_application

    out: KubernetesScalingApps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.kubernetes_scaling_application._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: KubernetesScalingApps) -> list:
    import capo_arc_region_switch.types.kubernetes_scaling_application

    out: list = []
    for item in value:
        out.append(
            capo_arc_region_switch.types.kubernetes_scaling_application._serialize_cbor(
                item
            )
        )
    return out


def _deserialize_cbor(data: list) -> KubernetesScalingApps:
    import capo_arc_region_switch.types.kubernetes_scaling_application

    out: KubernetesScalingApps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_arc_region_switch.types.kubernetes_scaling_application._deserialize_cbor(
                item
            )
        )
    return out
