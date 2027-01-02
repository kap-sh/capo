"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseCriterion``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_criterion


class CaseCriterionEvaluatorMember(TypedDict, closed=True):
    evaluator: "capo_cloudwatchomni.types.evaluator_criterion.EvaluatorCriterion"


CaseCriterion: TypeAlias = CaseCriterionEvaluatorMember | UnknownUnionMember


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CaseCriterion) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CaseCriterion: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "evaluator" in value:
        import capo_cloudwatchomni.types.evaluator_criterion

        return {
            "evaluator": capo_cloudwatchomni.types.evaluator_criterion._serialize_cbor(
                value["evaluator"]
            )
        }
    else:
        raise SerializationError("CaseCriterion: no variant present")


def _deserialize_cbor(data: dict) -> CaseCriterion:
    if data.get("evaluator") is not None:
        import capo_cloudwatchomni.types.evaluator_criterion

        return {
            "evaluator": capo_cloudwatchomni.types.evaluator_criterion._deserialize_cbor(
                data["evaluator"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CaseCriterion: no recognized variant key")


def _redact_sensitive(value: CaseCriterion) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "evaluator" in value:
        import capo_cloudwatchomni.types.evaluator_criterion

        out["evaluator"] = (
            capo_cloudwatchomni.types.evaluator_criterion._redact_sensitive(
                value["evaluator"]
            )
        )
    return out
