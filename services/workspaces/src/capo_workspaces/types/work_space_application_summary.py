"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkSpaceApplicationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.work_space_application_id
    import capo_workspaces.types.work_space_application_summary_display_name


class WorkSpaceApplicationSummary(TypedDict, closed=True):
    application_id: (
        "capo_workspaces.types.work_space_application_id.WorkSpaceApplicationId"
    )
    """<p>The identifier of the WorkSpaces application. Use it to associate and deploy the application again after a restore.</p>"""
    display_name: NotRequired[
        "capo_workspaces.types.work_space_application_summary_display_name.WorkSpaceApplicationSummaryDisplayName"
    ]
    """<p>The display name of the application. Use <code>ApplicationId</code> to identify or compare applications. This member is absent when WorkSpaces can't resolve the name.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkSpaceApplicationSummary) -> dict:
    out: dict = {}
    out["ApplicationId"] = value["application_id"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> WorkSpaceApplicationSummary:
    out: WorkSpaceApplicationSummary = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkSpaceApplicationSummary) -> dict:
    out: dict = {}
    out["ApplicationId"] = value["application_id"]
    if "display_name" in value:
        out["DisplayName"] = value["display_name"]
    return out


def deserialize_cbor(data: dict) -> WorkSpaceApplicationSummary:
    out: WorkSpaceApplicationSummary = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    return out
