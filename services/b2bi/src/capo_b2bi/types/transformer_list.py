"""Generated from Smithy shape ``com.amazonaws.b2bi#TransformerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_b2bi.types.transformer_summary

TransformerList: TypeAlias = list[
    "capo_b2bi.types.transformer_summary.TransformerSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> TransformerList:
    import capo_b2bi.types.transformer_summary

    out: TransformerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_b2bi.types.transformer_summary._deserialize_aws_json_1_0(item))
    return out
