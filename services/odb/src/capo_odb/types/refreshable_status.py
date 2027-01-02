"""Generated from Smithy shape ``com.amazonaws.odb#RefreshableStatus``."""

from typing import Literal, TypeAlias, cast

RefreshableStatus: TypeAlias = Literal[
    "REFRESHING",
    "NOT_REFRESHING",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> RefreshableStatus:
    return cast(RefreshableStatus, data)
