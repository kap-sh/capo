"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#AssociatedResources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.associated_resource

AssociatedResources: TypeAlias = list[
    "capo_partnercentral_benefits.types.associated_resource.AssociatedResource"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssociatedResources) -> list:
    import capo_partnercentral_benefits.types.associated_resource

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_benefits.types.associated_resource._serialize_aws_json_1_0(
                item
            )
        )
    return out
