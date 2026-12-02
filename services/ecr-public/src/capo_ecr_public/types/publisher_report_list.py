"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PublisherReportList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.publisher_report

PublisherReportList: TypeAlias = list[
    "capo_ecr_public.types.publisher_report.PublisherReport"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: PublisherReportList) -> list:
    import capo_ecr_public.types.publisher_report

    out: list = []
    for item in value:
        out.append(capo_ecr_public.types.publisher_report.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> PublisherReportList:
    import capo_ecr_public.types.publisher_report

    out: PublisherReportList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.publisher_report.deserialize_aws_json_1_1(item)
        )
    return out
