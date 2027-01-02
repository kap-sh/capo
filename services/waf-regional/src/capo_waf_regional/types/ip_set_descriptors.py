"""Generated from Smithy shape ``com.amazonaws.wafregional#IPSetDescriptors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.ip_set_descriptor

IPSetDescriptors: TypeAlias = list[
    "capo_waf_regional.types.ip_set_descriptor.IPSetDescriptor"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IPSetDescriptors:
    import capo_waf_regional.types.ip_set_descriptor

    out: IPSetDescriptors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_waf_regional.types.ip_set_descriptor._deserialize_aws_json_1_1(item)
        )
    return out
