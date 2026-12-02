"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardSortBy``."""

from typing import Literal, TypeAlias, cast

"""<p>The field to sort leaderboard candidates by.</p>"""
LeaderboardSortBy: TypeAlias = Literal[
    "CREATION_TIME",
    "METRIC",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LeaderboardSortBy) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> LeaderboardSortBy:
    return cast(LeaderboardSortBy, data)
