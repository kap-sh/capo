"""Generated from Smithy shape ``com.amazonaws.sns#MessageAttributeMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sns.types.message_attribute_value
    import capo_sns.types.string

MessageAttributeMap: TypeAlias = dict[
    "capo_sns.types.string.String",
    "capo_sns.types.message_attribute_value.MessageAttributeValue",
]


# --- awsQuery ser/de ---
def _serialize_query(
    input_to_serialize: MessageAttributeMap, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sns.types.message_attribute_value

    for n, (key, value) in enumerate(input_to_serialize.items(), 1):
        pairs.append((f"{prefix}.entry.{n}.Name", str(key)))
        capo_sns.types.message_attribute_value._serialize_query(
            value, pairs, f"{prefix}.entry.{n}.Value"
        )


def _serialize_query_flat(
    input_to_serialize: MessageAttributeMap, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sns.types.message_attribute_value

    for n, (key, value) in enumerate(input_to_serialize.items(), 1):
        pairs.append((f"{prefix}.{n}.Name", str(key)))
        capo_sns.types.message_attribute_value._serialize_query(
            value, pairs, f"{prefix}.{n}.Value"
        )
