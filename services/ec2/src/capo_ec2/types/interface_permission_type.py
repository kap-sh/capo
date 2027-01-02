"""Generated from Smithy shape ``com.amazonaws.ec2#InterfacePermissionType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InterfacePermissionType: TypeAlias = Literal[
    "INSTANCE-ATTACH",
    "EIP-ASSOCIATE",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: InterfacePermissionType) -> str:
    return value


def _from_ec2_query_text(text: str) -> InterfacePermissionType:
    return cast(InterfacePermissionType, text)


def _serialize_ec2_query(
    value: InterfacePermissionType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> InterfacePermissionType:
    return _from_ec2_query_text(el.text or "")
