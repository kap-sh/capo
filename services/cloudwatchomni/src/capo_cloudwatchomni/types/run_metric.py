"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#RunMetric``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_ref


class RunMetricPassRateMember(TypedDict, closed=True):
    passRate: "None"


class RunMetricNotScoredRateMember(TypedDict, closed=True):
    notScoredRate: "None"


class RunMetricEvaluatorAverageMember(TypedDict, closed=True):
    evaluatorAverage: "capo_cloudwatchomni.types.evaluator_ref.EvaluatorRef"


class RunMetricRegressedCasesMember(TypedDict, closed=True):
    regressedCases: "None"


class RunMetricFixedCasesMember(TypedDict, closed=True):
    fixedCases: "None"


class RunMetricRegressedScoresMember(TypedDict, closed=True):
    regressedScores: "None"


class RunMetricUnpairedCaseRateMember(TypedDict, closed=True):
    unpairedCaseRate: "None"


RunMetric: TypeAlias = (
    RunMetricPassRateMember
    | RunMetricNotScoredRateMember
    | RunMetricEvaluatorAverageMember
    | RunMetricRegressedCasesMember
    | RunMetricFixedCasesMember
    | RunMetricRegressedScoresMember
    | RunMetricUnpairedCaseRateMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RunMetric) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RunMetric: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "passRate" in value:
        return {"passRate": {}}
    elif "notScoredRate" in value:
        return {"notScoredRate": {}}
    elif "evaluatorAverage" in value:
        import capo_cloudwatchomni.types.evaluator_ref

        return {
            "evaluatorAverage": capo_cloudwatchomni.types.evaluator_ref._serialize_cbor(
                value["evaluatorAverage"]
            )
        }
    elif "regressedCases" in value:
        return {"regressedCases": {}}
    elif "fixedCases" in value:
        return {"fixedCases": {}}
    elif "regressedScores" in value:
        return {"regressedScores": {}}
    elif "unpairedCaseRate" in value:
        return {"unpairedCaseRate": {}}
    else:
        raise SerializationError("RunMetric: no variant present")


def _deserialize_cbor(data: dict) -> RunMetric:
    if data.get("passRate") is not None:
        return {"passRate": None}
    elif data.get("notScoredRate") is not None:
        return {"notScoredRate": None}
    elif data.get("evaluatorAverage") is not None:
        import capo_cloudwatchomni.types.evaluator_ref

        return {
            "evaluatorAverage": capo_cloudwatchomni.types.evaluator_ref._deserialize_cbor(
                data["evaluatorAverage"]
            )
        }
    elif data.get("regressedCases") is not None:
        return {"regressedCases": None}
    elif data.get("fixedCases") is not None:
        return {"fixedCases": None}
    elif data.get("regressedScores") is not None:
        return {"regressedScores": None}
    elif data.get("unpairedCaseRate") is not None:
        return {"unpairedCaseRate": None}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RunMetric: no recognized variant key")
