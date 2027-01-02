"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardSortOrder``."""

from typing import Literal, TypeAlias

"""<p>The order to sort leaderboard candidates in.</p>"""
LeaderboardSortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardSortOrder) -> str:
    return value
