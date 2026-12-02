"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#PassLabelList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.evaluator_label

PassLabelList: TypeAlias = list[
    "capo_cloudwatchomni.types.evaluator_label.EvaluatorLabel"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PassLabelList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> PassLabelList:
    return [item for item in data if item is not None]


def redact_sensitive(value: PassLabelList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
