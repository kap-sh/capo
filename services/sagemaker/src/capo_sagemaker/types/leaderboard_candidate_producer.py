"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateProducer``."""

from typing import Literal, TypeAlias, cast

"""<p>The source that produced an evaluation result.</p>"""
LeaderboardCandidateProducer: TypeAlias = Literal[
    "MLFLOW",
    "EXTERNAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardCandidateProducer) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> LeaderboardCandidateProducer:
    return cast(LeaderboardCandidateProducer, data)
