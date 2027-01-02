"""Generated from Smithy shape ``com.amazonaws.ec2#ResourceTypeRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.resource_type_request

ResourceTypeRequestList: TypeAlias = list[
    "capo_ec2.types.resource_type_request.ResourceTypeRequest"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ResourceTypeRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.resource_type_request

        capo_ec2.types.resource_type_request._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
