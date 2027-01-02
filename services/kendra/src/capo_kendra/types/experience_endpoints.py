"""Generated from Smithy shape ``com.amazonaws.kendra#ExperienceEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.experience_endpoint

ExperienceEndpoints: TypeAlias = list[
    "capo_kendra.types.experience_endpoint.ExperienceEndpoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExperienceEndpoints:
    import capo_kendra.types.experience_endpoint

    out: ExperienceEndpoints = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.experience_endpoint._deserialize_aws_json_1_1(item)
        )
    return out
