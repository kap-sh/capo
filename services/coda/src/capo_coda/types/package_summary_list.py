"""Generated from Smithy shape ``com.amazonaws.coda#PackageSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.package_summary

PackageSummaryList: TypeAlias = list["capo_coda.types.package_summary.PackageSummary"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PackageSummaryList) -> list:
    import capo_coda.types.package_summary

    out: list = []
    for item in value:
        out.append(capo_coda.types.package_summary.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> PackageSummaryList:
    import capo_coda.types.package_summary

    out: PackageSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.package_summary.deserialize_aws_json_1_0(item))
    return out
