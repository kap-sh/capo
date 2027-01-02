"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#LambdaEventSourceMappingUngraceful``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior


class LambdaEventSourceMappingUngraceful(TypedDict, closed=True):
    behavior: "capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior.LambdaEventSourceMappingUngracefulBehavior"
    """<p>Set to <code>skip</code> to skip executing this event source mapping step during an ungraceful execution.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: LambdaEventSourceMappingUngraceful) -> dict:
    out: dict = {}
    import capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior

    out["behavior"] = (
        capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior._serialize_aws_json_1_0(
            value.get("behavior", "skip")
        )
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> LambdaEventSourceMappingUngraceful:
    out: LambdaEventSourceMappingUngraceful = {}  # type: ignore[typeddict-item]
    if data.get("behavior") is not None:
        import capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior

        out["behavior"] = (
            capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior._deserialize_aws_json_1_0(
                data["behavior"]
            )
        )
    else:
        out["behavior"] = "skip"
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: LambdaEventSourceMappingUngraceful) -> dict:
    out: dict = {}
    import capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior

    out["behavior"] = (
        capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior._serialize_cbor(
            value.get("behavior", "skip")
        )
    )
    return out


def _deserialize_cbor(data: dict) -> LambdaEventSourceMappingUngraceful:
    out: LambdaEventSourceMappingUngraceful = {}  # type: ignore[typeddict-item]
    if data.get("behavior") is not None:
        import capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior

        out["behavior"] = (
            capo_arc_region_switch.types.lambda_event_source_mapping_ungraceful_behavior._deserialize_cbor(
                data["behavior"]
            )
        )
    else:
        out["behavior"] = "skip"
    return out
