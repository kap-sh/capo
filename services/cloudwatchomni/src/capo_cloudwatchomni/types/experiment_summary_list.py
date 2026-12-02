"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExperimentSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.experiment_summary

ExperimentSummaryList: TypeAlias = list[
    "capo_cloudwatchomni.types.experiment_summary.ExperimentSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExperimentSummaryList) -> list:
    import capo_cloudwatchomni.types.experiment_summary

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.experiment_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> ExperimentSummaryList:
    import capo_cloudwatchomni.types.experiment_summary

    out: ExperimentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.experiment_summary.deserialize_cbor(item))
    return out


def redact_sensitive(value: ExperimentSummaryList) -> list[Any]:
    import capo_cloudwatchomni.types.experiment_summary

    return [
        capo_cloudwatchomni.types.experiment_summary.redact_sensitive(item)
        for item in value
    ]
