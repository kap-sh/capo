"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardSortBy``."""

from typing import Literal, TypeAlias

"""<p>The field to sort leaderboard candidates by.</p>"""
LeaderboardSortBy: TypeAlias = Literal[
    "CREATION_TIME",
    "METRIC",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardSortBy) -> str:
    return value
