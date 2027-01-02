"""Generated from Smithy shape ``com.amazonaws.ec2#AddPrefixListEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.add_prefix_list_entry

AddPrefixListEntries: TypeAlias = list[
    "capo_ec2.types.add_prefix_list_entry.AddPrefixListEntry"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AddPrefixListEntries, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.add_prefix_list_entry

        capo_ec2.types.add_prefix_list_entry._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
