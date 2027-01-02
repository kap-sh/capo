"""Generated from Smithy shape ``com.amazonaws.ec2#ImageUsageResourceTypeOptionRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.image_usage_resource_type_option_request

ImageUsageResourceTypeOptionRequestList: TypeAlias = list[
    "capo_ec2.types.image_usage_resource_type_option_request.ImageUsageResourceTypeOptionRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImageUsageResourceTypeOptionRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.image_usage_resource_type_option_request

        capo_ec2.types.image_usage_resource_type_option_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
