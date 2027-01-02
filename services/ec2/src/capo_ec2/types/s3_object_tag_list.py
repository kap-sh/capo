"""Generated from Smithy shape ``com.amazonaws.ec2#S3ObjectTagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.s3_object_tag

S3ObjectTagList: TypeAlias = list["capo_ec2.types.s3_object_tag.S3ObjectTag"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: S3ObjectTagList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.s3_object_tag

        capo_ec2.types.s3_object_tag._serialize_ec2_query(item, pairs, f"{prefix}.{n}")
