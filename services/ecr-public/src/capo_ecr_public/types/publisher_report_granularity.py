"""Generated from Smithy shape ``com.amazonaws.ecrpublic#PublisherReportGranularity``."""

from typing import Literal, TypeAlias, cast

PublisherReportGranularity: TypeAlias = Literal[
    "WEEKLY",
    "MONTHLY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PublisherReportGranularity) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> PublisherReportGranularity:
    return cast(PublisherReportGranularity, data)
