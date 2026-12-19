"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestEvaluationCriteria``."""

from typing import Literal, TypeAlias, cast

"""<p>How AWS Resilience Hub evaluates the runs of a test. Same values as <code>TestTemplateEvaluationCriteria</code>.</p>"""
TestEvaluationCriteria: TypeAlias = Literal[
    "RTO",
    "SUSTAINED_HEALTH",
]


# --- restJson1 ser/de ---
def serialize_json(value: TestEvaluationCriteria) -> str:
    return value


def deserialize_json(data: str) -> TestEvaluationCriteria:
    return cast(TestEvaluationCriteria, data)
