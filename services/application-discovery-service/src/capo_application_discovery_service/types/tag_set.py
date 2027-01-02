"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#TagSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.tag

TagSet: TypeAlias = list["capo_application_discovery_service.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagSet) -> list:
    import capo_application_discovery_service.types.tag

    out: list = []
    for item in value:
        out.append(
            capo_application_discovery_service.types.tag._serialize_aws_json_1_1(item)
        )
    return out
