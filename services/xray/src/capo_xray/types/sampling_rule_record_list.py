"""Generated from Smithy shape ``com.amazonaws.xray#SamplingRuleRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.sampling_rule_record

SamplingRuleRecordList: TypeAlias = list[
    "capo_xray.types.sampling_rule_record.SamplingRuleRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SamplingRuleRecordList:
    import capo_xray.types.sampling_rule_record

    out: SamplingRuleRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.sampling_rule_record._deserialize_json(item))
    return out
