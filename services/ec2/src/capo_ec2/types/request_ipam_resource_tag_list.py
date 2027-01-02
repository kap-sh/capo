"""Generated from Smithy shape ``com.amazonaws.ec2#RequestIpamResourceTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.request_ipam_resource_tag

RequestIpamResourceTagList: TypeAlias = list[
    "capo_ec2.types.request_ipam_resource_tag.RequestIpamResourceTag"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RequestIpamResourceTagList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.request_ipam_resource_tag

        capo_ec2.types.request_ipam_resource_tag._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
