"""Generated from Smithy shape ``com.amazonaws.workspaces#SnapshotPropertyDifferenceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.installed_applications_difference


class SnapshotPropertyDifferenceDetails(TypedDict, closed=True):
    installed_applications: NotRequired[
        "capo_workspaces.types.installed_applications_difference.InstalledApplicationsDifference"
    ]
    """<p>The details of an <code>INSTALLED_APPLICATIONS</code> difference.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SnapshotPropertyDifferenceDetails:
    out: SnapshotPropertyDifferenceDetails = {}  # type: ignore[typeddict-item]
    if data.get("InstalledApplications") is not None:
        import capo_workspaces.types.installed_applications_difference

        out["installed_applications"] = (
            capo_workspaces.types.installed_applications_difference._deserialize_aws_json_1_1(
                data["InstalledApplications"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SnapshotPropertyDifferenceDetails:
    out: SnapshotPropertyDifferenceDetails = {}  # type: ignore[typeddict-item]
    if data.get("InstalledApplications") is not None:
        import capo_workspaces.types.installed_applications_difference

        out["installed_applications"] = (
            capo_workspaces.types.installed_applications_difference._deserialize_cbor(
                data["InstalledApplications"]
            )
        )
    return out
