"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentRunSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_run_summary

ExperimentRunSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.experiment_run_summary.ExperimentRunSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ExperimentRunSummaryList:
    import capo_cloudwatchomni.types.experiment_run_summary

    out: ExperimentRunSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.experiment_run_summary._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: ExperimentRunSummaryList) -> list[Any]:
    import capo_cloudwatchomni.types.experiment_run_summary

    return [
        capo_cloudwatchomni.types.experiment_run_summary._redact_sensitive(item)
        for item in value
    ]
