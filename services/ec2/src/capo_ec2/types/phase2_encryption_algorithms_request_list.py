"""Generated from Smithy shape ``com.amazonaws.ec2#Phase2EncryptionAlgorithmsRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.phase2_encryption_algorithms_request_list_value

Phase2EncryptionAlgorithmsRequestList: TypeAlias = list[
    "capo_ec2.types.phase2_encryption_algorithms_request_list_value.Phase2EncryptionAlgorithmsRequestListValue"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: Phase2EncryptionAlgorithmsRequestList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.phase2_encryption_algorithms_request_list_value

        capo_ec2.types.phase2_encryption_algorithms_request_list_value._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
