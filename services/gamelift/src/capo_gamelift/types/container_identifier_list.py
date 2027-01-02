"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.container_identifier

ContainerIdentifierList: TypeAlias = list[
    "capo_gamelift.types.container_identifier.ContainerIdentifier"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerIdentifierList:
    import capo_gamelift.types.container_identifier

    out: ContainerIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.container_identifier._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ContainerIdentifierList:
    import capo_gamelift.types.container_identifier

    out: ContainerIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.container_identifier._deserialize_cbor(item))
    return out
