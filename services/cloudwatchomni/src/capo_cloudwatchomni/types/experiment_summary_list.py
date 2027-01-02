"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_summary

ExperimentSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.experiment_summary.ExperimentSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ExperimentSummaryList:
    import capo_cloudwatchomni.types.experiment_summary

    out: ExperimentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.experiment_summary._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ExperimentSummaryList) -> list[Any]:
    import capo_cloudwatchomni.types.experiment_summary

    return [
        capo_cloudwatchomni.types.experiment_summary._redact_sensitive(item)
        for item in value
    ]
