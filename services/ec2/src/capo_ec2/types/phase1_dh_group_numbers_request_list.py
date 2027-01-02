"""Generated from Smithy shape ``com.amazonaws.ec2#Phase1DHGroupNumbersRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.phase1_dh_group_numbers_request_list_value

Phase1DHGroupNumbersRequestList: TypeAlias = list[
    "capo_ec2.types.phase1_dh_group_numbers_request_list_value.Phase1DHGroupNumbersRequestListValue"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: Phase1DHGroupNumbersRequestList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.phase1_dh_group_numbers_request_list_value

        capo_ec2.types.phase1_dh_group_numbers_request_list_value._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
