"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PublisherReportType``."""

from typing import Literal, TypeAlias, cast

PublisherReportType: TypeAlias = Literal[
    "SUMMARY",
    "TRENDS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PublisherReportType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> PublisherReportType:
    return cast(PublisherReportType, data)
