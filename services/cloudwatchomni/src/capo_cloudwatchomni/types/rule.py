"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#Rule``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_rule
    import capo_cloudwatchomni.types.telemetry_rule


class RuleTelemetryRuleMember(TypedDict, closed=True):
    telemetryRule: "capo_cloudwatchomni.types.telemetry_rule.TelemetryRule"


class RuleSloRuleMember(TypedDict, closed=True):
    sloRule: "capo_cloudwatchomni.types.slo_rule.SloRule"


Rule: TypeAlias = RuleTelemetryRuleMember | RuleSloRuleMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Rule) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Rule: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "telemetryRule" in value:
        import capo_cloudwatchomni.types.telemetry_rule

        return {
            "telemetryRule": capo_cloudwatchomni.types.telemetry_rule._serialize_cbor(
                value["telemetryRule"]
            )
        }
    elif "sloRule" in value:
        import capo_cloudwatchomni.types.slo_rule

        return {
            "sloRule": capo_cloudwatchomni.types.slo_rule._serialize_cbor(
                value["sloRule"]
            )
        }
    else:
        raise SerializationError("Rule: no variant present")


def _deserialize_cbor(data: dict) -> Rule:
    if data.get("telemetryRule") is not None:
        import capo_cloudwatchomni.types.telemetry_rule

        return {
            "telemetryRule": capo_cloudwatchomni.types.telemetry_rule._deserialize_cbor(
                data["telemetryRule"]
            )
        }
    elif data.get("sloRule") is not None:
        import capo_cloudwatchomni.types.slo_rule

        return {
            "sloRule": capo_cloudwatchomni.types.slo_rule._deserialize_cbor(
                data["sloRule"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Rule: no recognized variant key")
