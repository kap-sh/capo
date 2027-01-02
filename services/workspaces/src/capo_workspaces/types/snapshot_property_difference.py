"""Generated from Smithy shape ``com.amazonaws.workspaces#SnapshotPropertyDifference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.snapshot_property_difference_details
    import capo_workspaces.types.snapshot_property_name


class SnapshotPropertyDifference(TypedDict, closed=True):
    property_name: NotRequired[
        "capo_workspaces.types.snapshot_property_name.SnapshotPropertyName"
    ]
    """<p>The property that differs. The possible values are:</p> <ul> <li> <p> <code>INSTALLED_APPLICATIONS</code> means that applications installed when the snapshot was taken aren't installed on the WorkSpace now.</p> </li> <li> <p> <code>PROTOCOL_COMPATIBILITY</code> means that the streaming protocol of the WorkSpace changed after the snapshot was taken. You can use the snapshot only to rebuild the WorkSpace.</p> </li> <li> <p> <code>FIRMWARE_COMPATIBILITY</code> means that the firmware of the WorkSpace changed after the snapshot was taken. You can use the snapshot only to rebuild the WorkSpace.</p> </li> </ul>"""
    details: NotRequired[
        "capo_workspaces.types.snapshot_property_difference_details.SnapshotPropertyDifferenceDetails"
    ]
    """<p>The details of the difference that <code>PropertyName</code> names. This member is absent when the property has no details to report.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SnapshotPropertyDifference:
    out: SnapshotPropertyDifference = {}  # type: ignore[typeddict-item]
    if data.get("PropertyName") is not None:
        import capo_workspaces.types.snapshot_property_name

        out["property_name"] = (
            capo_workspaces.types.snapshot_property_name._deserialize_aws_json_1_1(
                data["PropertyName"]
            )
        )
    if data.get("Details") is not None:
        import capo_workspaces.types.snapshot_property_difference_details

        out["details"] = (
            capo_workspaces.types.snapshot_property_difference_details._deserialize_aws_json_1_1(
                data["Details"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SnapshotPropertyDifference:
    out: SnapshotPropertyDifference = {}  # type: ignore[typeddict-item]
    if data.get("PropertyName") is not None:
        import capo_workspaces.types.snapshot_property_name

        out["property_name"] = (
            capo_workspaces.types.snapshot_property_name._deserialize_cbor(
                data["PropertyName"]
            )
        )
    if data.get("Details") is not None:
        import capo_workspaces.types.snapshot_property_difference_details

        out["details"] = (
            capo_workspaces.types.snapshot_property_difference_details._deserialize_cbor(
                data["Details"]
            )
        )
    return out
