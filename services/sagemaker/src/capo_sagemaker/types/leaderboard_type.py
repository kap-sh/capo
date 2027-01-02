"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a leaderboard.</p>"""
LeaderboardType: TypeAlias = Literal["CUSTOMER_MODEL",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> LeaderboardType:
    return cast(LeaderboardType, data)
