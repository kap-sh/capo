"""Generated from Smithy shape ``com.amazonaws.wafv2#RedactedFields``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.field_to_match

RedactedFields: TypeAlias = list["capo_wafv2.types.field_to_match.FieldToMatch"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RedactedFields) -> list:
    import capo_wafv2.types.field_to_match

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.field_to_match._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> RedactedFields:
    import capo_wafv2.types.field_to_match

    out: RedactedFields = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.field_to_match._deserialize_aws_json_1_1(item))
    return out
