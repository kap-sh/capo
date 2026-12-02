"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_run_summary

ExperimentRunSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.experiment_run_summary.ExperimentRunSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentRunSummaryList) -> list:
    import capo_cloudwatchomni.types.experiment_run_summary

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatchomni.types.experiment_run_summary.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> ExperimentRunSummaryList:
    import capo_cloudwatchomni.types.experiment_run_summary

    out: ExperimentRunSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.experiment_run_summary.deserialize_cbor(item)
        )
    return out


def redact_sensitive(value: ExperimentRunSummaryList) -> list[Any]:
    import capo_cloudwatchomni.types.experiment_run_summary

    return [
        capo_cloudwatchomni.types.experiment_run_summary.redact_sensitive(item)
        for item in value
    ]
