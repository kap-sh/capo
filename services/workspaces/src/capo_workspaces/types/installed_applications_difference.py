"""Generated from Smithy shape ``com.amazonaws.workspaces#InstalledApplicationsDifference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.work_space_application_summary_list


class InstalledApplicationsDifference(TypedDict, closed=True):
    removed_applications: NotRequired[
        "capo_workspaces.types.work_space_application_summary_list.WorkSpaceApplicationSummaryList"
    ]
    """<p>The applications that were installed when the snapshot was taken and aren't installed on the WorkSpace now. Restoring the snapshot restores the files of these applications, but it doesn't update the WorkSpaces application metadata. Associate and deploy each application again before you use it.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InstalledApplicationsDifference) -> dict:
    out: dict = {}
    if "removed_applications" in value:
        import capo_workspaces.types.work_space_application_summary_list

        out["RemovedApplications"] = (
            capo_workspaces.types.work_space_application_summary_list.serialize_aws_json_1_1(
                value["removed_applications"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InstalledApplicationsDifference:
    out: InstalledApplicationsDifference = {}  # type: ignore[typeddict-item]
    if data.get("RemovedApplications") is not None:
        import capo_workspaces.types.work_space_application_summary_list

        out["removed_applications"] = (
            capo_workspaces.types.work_space_application_summary_list.deserialize_aws_json_1_1(
                data["RemovedApplications"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: InstalledApplicationsDifference) -> dict:
    out: dict = {}
    if "removed_applications" in value:
        import capo_workspaces.types.work_space_application_summary_list

        out["RemovedApplications"] = (
            capo_workspaces.types.work_space_application_summary_list.serialize_cbor(
                value["removed_applications"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> InstalledApplicationsDifference:
    out: InstalledApplicationsDifference = {}  # type: ignore[typeddict-item]
    if data.get("RemovedApplications") is not None:
        import capo_workspaces.types.work_space_application_summary_list

        out["removed_applications"] = (
            capo_workspaces.types.work_space_application_summary_list.deserialize_cbor(
                data["RemovedApplications"]
            )
        )
    return out
