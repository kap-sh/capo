"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#LambdaList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.lambdas

LambdaList: TypeAlias = list["capo_arc_region_switch.types.lambdas.Lambdas"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LambdaList) -> list:
    import capo_arc_region_switch.types.lambdas

    out: list = []
    for item in value:
        out.append(capo_arc_region_switch.types.lambdas._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> LambdaList:
    import capo_arc_region_switch.types.lambdas

    out: LambdaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_arc_region_switch.types.lambdas._deserialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LambdaList) -> list:
    import capo_arc_region_switch.types.lambdas

    out: list = []
    for item in value:
        out.append(capo_arc_region_switch.types.lambdas._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> LambdaList:
    import capo_arc_region_switch.types.lambdas

    out: LambdaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_arc_region_switch.types.lambdas._deserialize_cbor(item))
    return out


def _redact_sensitive(value: LambdaList) -> list[Any]:
    import capo_arc_region_switch.types.lambdas

    return [
        capo_arc_region_switch.types.lambdas._redact_sensitive(item) for item in value
    ]
