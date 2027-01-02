"""Generated from Smithy shape ``com.amazonaws.workspaces#SnapshotProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.snapshot_property_difference_list


class SnapshotProperties(TypedDict, closed=True):
    property_differences: NotRequired[
        "capo_workspaces.types.snapshot_property_difference_list.SnapshotPropertyDifferenceList"
    ]
    """<p>The differences between the snapshot and the WorkSpace as it is now.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SnapshotProperties:
    out: SnapshotProperties = {}  # type: ignore[typeddict-item]
    if data.get("PropertyDifferences") is not None:
        import capo_workspaces.types.snapshot_property_difference_list

        out["property_differences"] = (
            capo_workspaces.types.snapshot_property_difference_list._deserialize_aws_json_1_1(
                data["PropertyDifferences"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SnapshotProperties:
    out: SnapshotProperties = {}  # type: ignore[typeddict-item]
    if data.get("PropertyDifferences") is not None:
        import capo_workspaces.types.snapshot_property_difference_list

        out["property_differences"] = (
            capo_workspaces.types.snapshot_property_difference_list._deserialize_cbor(
                data["PropertyDifferences"]
            )
        )
    return out
