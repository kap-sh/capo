"""Generated from Smithy shape ``com.amazonaws.wafv2#ApplicationAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.application_attribute

ApplicationAttributes: TypeAlias = list[
    "capo_wafv2.types.application_attribute.ApplicationAttribute"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ApplicationAttributes) -> list:
    import capo_wafv2.types.application_attribute

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.application_attribute._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ApplicationAttributes:
    import capo_wafv2.types.application_attribute

    out: ApplicationAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.application_attribute._deserialize_aws_json_1_1(item)
        )
    return out
