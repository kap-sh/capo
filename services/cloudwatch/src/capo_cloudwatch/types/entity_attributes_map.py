"""Generated from Smithy shape ``com.amazonaws.cloudwatch#EntityAttributesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch.types.entity_attributes_map_key_string
    import capo_cloudwatch.types.entity_attributes_map_value_string

EntityAttributesMap: TypeAlias = dict[
    "capo_cloudwatch.types.entity_attributes_map_key_string.EntityAttributesMapKeyString",
    "capo_cloudwatch.types.entity_attributes_map_value_string.EntityAttributesMapValueString",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(input_to_serialize: EntityAttributesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    input_to_serialize: EntityAttributesMap, pairs: list[tuple[str, str]], prefix: str
) -> None:
    for n, (key, value) in enumerate(input_to_serialize.items(), 1):
        pairs.append((f"{prefix}.entry.{n}.key", str(key)))
        pairs.append((f"{prefix}.entry.{n}.value", str(value)))


def _serialize_query_flat(
    input_to_serialize: EntityAttributesMap, pairs: list[tuple[str, str]], prefix: str
) -> None:
    for n, (key, value) in enumerate(input_to_serialize.items(), 1):
        pairs.append((f"{prefix}.{n}.key", str(key)))
        pairs.append((f"{prefix}.{n}.value", str(value)))


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: EntityAttributesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
