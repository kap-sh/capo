"""Generated from Smithy shape ``com.amazonaws.servicequotas#InputTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_quotas.types.tag

InputTags: TypeAlias = list["capo_service_quotas.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputTags) -> list:
    import capo_service_quotas.types.tag

    out: list = []
    for item in value:
        out.append(capo_service_quotas.types.tag._serialize_aws_json_1_1(item))
    return out
