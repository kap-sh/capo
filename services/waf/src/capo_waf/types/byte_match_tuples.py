"""Generated from Smithy shape ``com.amazonaws.waf#ByteMatchTuples``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf.types.byte_match_tuple

ByteMatchTuples: TypeAlias = list["capo_waf.types.byte_match_tuple.ByteMatchTuple"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ByteMatchTuples:
    import capo_waf.types.byte_match_tuple

    out: ByteMatchTuples = []
    for item in data:
        if item is None:
            continue
        out.append(capo_waf.types.byte_match_tuple._deserialize_aws_json_1_1(item))
    return out
