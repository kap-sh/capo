"""Generated from Smithy shape ``com.amazonaws.glue#CrawlerProvisioningStatus``."""

from typing import Literal, TypeAlias, cast

CrawlerProvisioningStatus: TypeAlias = Literal[
    "PROVISIONING",
    "PROVISIONED",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CrawlerProvisioningStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CrawlerProvisioningStatus:
    return cast(CrawlerProvisioningStatus, data)
