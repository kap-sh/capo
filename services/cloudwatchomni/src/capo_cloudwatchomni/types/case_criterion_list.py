"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CaseCriterionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.case_criterion

CaseCriterionList: TypeAlias = list[
    "capo_cloudwatchomni.types.case_criterion.CaseCriterion"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CaseCriterionList) -> list:
    import capo_cloudwatchomni.types.case_criterion

    out: list = []
    for item in value:
        out.append(capo_cloudwatchomni.types.case_criterion.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CaseCriterionList:
    import capo_cloudwatchomni.types.case_criterion

    out: CaseCriterionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatchomni.types.case_criterion.deserialize_cbor(item))
    return out


def redact_sensitive(value: CaseCriterionList) -> list[Any]:
    import capo_cloudwatchomni.types.case_criterion

    return [
        capo_cloudwatchomni.types.case_criterion.redact_sensitive(item)
        for item in value
    ]
