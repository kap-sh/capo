"""Generated from Smithy shape ``com.amazonaws.ec2#RemovePrefixListEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.remove_prefix_list_entry

RemovePrefixListEntries: TypeAlias = list[
    "capo_ec2.types.remove_prefix_list_entry.RemovePrefixListEntry"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RemovePrefixListEntries, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.remove_prefix_list_entry

        capo_ec2.types.remove_prefix_list_entry._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
