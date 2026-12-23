"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkSpaceApplicationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.work_space_application_summary

WorkSpaceApplicationSummaryList: TypeAlias = list[
    "capo_workspaces.types.work_space_application_summary.WorkSpaceApplicationSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkSpaceApplicationSummaryList) -> list:
    import capo_workspaces.types.work_space_application_summary

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.work_space_application_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> WorkSpaceApplicationSummaryList:
    import capo_workspaces.types.work_space_application_summary

    out: WorkSpaceApplicationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.work_space_application_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkSpaceApplicationSummaryList) -> list:
    import capo_workspaces.types.work_space_application_summary

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.work_space_application_summary.serialize_cbor(item)
        )
    return out


def deserialize_cbor(data: list) -> WorkSpaceApplicationSummaryList:
    import capo_workspaces.types.work_space_application_summary

    out: WorkSpaceApplicationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.work_space_application_summary.deserialize_cbor(item)
        )
    return out
