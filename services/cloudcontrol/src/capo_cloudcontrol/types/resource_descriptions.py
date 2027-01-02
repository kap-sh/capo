"""Generated from Smithy shape ``com.amazonaws.cloudcontrol#ResourceDescriptions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudcontrol.types.resource_description

ResourceDescriptions: TypeAlias = list[
    "capo_cloudcontrol.types.resource_description.ResourceDescription"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResourceDescriptions:
    import capo_cloudcontrol.types.resource_description

    out: ResourceDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudcontrol.types.resource_description._deserialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: ResourceDescriptions) -> list[Any]:
    import capo_cloudcontrol.types.resource_description

    return [
        capo_cloudcontrol.types.resource_description._redact_sensitive(item)
        for item in value
    ]
