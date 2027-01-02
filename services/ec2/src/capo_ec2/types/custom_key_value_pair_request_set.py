"""Generated from Smithy shape ``com.amazonaws.ec2#CustomKeyValuePairRequestSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.custom_tag_key_value_request_pair

CustomKeyValuePairRequestSet: TypeAlias = list[
    "capo_ec2.types.custom_tag_key_value_request_pair.CustomTagKeyValueRequestPair"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CustomKeyValuePairRequestSet, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.custom_tag_key_value_request_pair

        capo_ec2.types.custom_tag_key_value_request_pair._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
