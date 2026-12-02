"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentCaseResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_case_result

ExperimentCaseResultList: TypeAlias = list[
    "capo_cloudwatchomni.types.experiment_case_result.ExperimentCaseResult"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentCaseResultList) -> list:
    import capo_cloudwatchomni.types.experiment_case_result

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatchomni.types.experiment_case_result.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> ExperimentCaseResultList:
    import capo_cloudwatchomni.types.experiment_case_result

    out: ExperimentCaseResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.experiment_case_result.deserialize_cbor(item)
        )
    return out


def redact_sensitive(value: ExperimentCaseResultList) -> list[Any]:
    import capo_cloudwatchomni.types.experiment_case_result

    return [
        capo_cloudwatchomni.types.experiment_case_result.redact_sensitive(item)
        for item in value
    ]
