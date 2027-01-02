"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentCaseResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_case_result

ExperimentCaseResultList: TypeAlias = list[
    "capo_cloudwatchomni.types.experiment_case_result.ExperimentCaseResult"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExperimentCaseResultList) -> list:
    import capo_cloudwatchomni.types.experiment_case_result

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatchomni.types.experiment_case_result._serialize_cbor(item)
        )
    return out


def _redact_sensitive(value: ExperimentCaseResultList) -> list[Any]:
    import capo_cloudwatchomni.types.experiment_case_result

    return [
        capo_cloudwatchomni.types.experiment_case_result._redact_sensitive(item)
        for item in value
    ]
