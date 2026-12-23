"""Generated from Smithy shape ``com.amazonaws.workspaces#SnapshotPropertyDifferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.snapshot_property_difference

SnapshotPropertyDifferenceList: TypeAlias = list[
    "capo_workspaces.types.snapshot_property_difference.SnapshotPropertyDifference"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapshotPropertyDifferenceList) -> list:
    import capo_workspaces.types.snapshot_property_difference

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.snapshot_property_difference.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> SnapshotPropertyDifferenceList:
    import capo_workspaces.types.snapshot_property_difference

    out: SnapshotPropertyDifferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.snapshot_property_difference.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SnapshotPropertyDifferenceList) -> list:
    import capo_workspaces.types.snapshot_property_difference

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.snapshot_property_difference.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> SnapshotPropertyDifferenceList:
    import capo_workspaces.types.snapshot_property_difference

    out: SnapshotPropertyDifferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.snapshot_property_difference.deserialize_cbor(item)
        )
    return out
