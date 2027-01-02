"""Generated from Smithy shape ``com.amazonaws.ec2#ImageUsageResourceTypeRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.image_usage_resource_type_request

ImageUsageResourceTypeRequestList: TypeAlias = list[
    "capo_ec2.types.image_usage_resource_type_request.ImageUsageResourceTypeRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ImageUsageResourceTypeRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.image_usage_resource_type_request

        capo_ec2.types.image_usage_resource_type_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
