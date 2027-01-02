"""Generated from Smithy shape ``com.amazonaws.b2bi#CapabilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_b2bi.types.capability_summary

CapabilityList: TypeAlias = list["capo_b2bi.types.capability_summary.CapabilitySummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CapabilityList:
    import capo_b2bi.types.capability_summary

    out: CapabilityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_b2bi.types.capability_summary._deserialize_aws_json_1_0(item))
    return out
