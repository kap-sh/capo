"""Generated from Smithy shape ``com.amazonaws.ec2#Phase1EncryptionAlgorithmsRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.phase1_encryption_algorithms_request_list_value

Phase1EncryptionAlgorithmsRequestList: TypeAlias = list[
    "capo_ec2.types.phase1_encryption_algorithms_request_list_value.Phase1EncryptionAlgorithmsRequestListValue"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: Phase1EncryptionAlgorithmsRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.phase1_encryption_algorithms_request_list_value

        capo_ec2.types.phase1_encryption_algorithms_request_list_value._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
