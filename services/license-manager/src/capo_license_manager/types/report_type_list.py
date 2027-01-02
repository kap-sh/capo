"""Generated from Smithy shape ``com.amazonaws.licensemanager#ReportTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.report_type

ReportTypeList: TypeAlias = list["capo_license_manager.types.report_type.ReportType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReportTypeList) -> list:
    import capo_license_manager.types.report_type

    out: list = []
    for item in value:
        out.append(capo_license_manager.types.report_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ReportTypeList:
    import capo_license_manager.types.report_type

    out: ReportTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.report_type._deserialize_aws_json_1_1(item)
        )
    return out
