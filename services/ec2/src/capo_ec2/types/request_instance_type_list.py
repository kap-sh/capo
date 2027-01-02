"""Generated from Smithy shape ``com.amazonaws.ec2#RequestInstanceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.instance_type

RequestInstanceTypeList: TypeAlias = list["capo_ec2.types.instance_type.InstanceType"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RequestInstanceTypeList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.instance_type

        capo_ec2.types.instance_type._serialize_ec2_query(item, pairs, f"{prefix}.{n}")
