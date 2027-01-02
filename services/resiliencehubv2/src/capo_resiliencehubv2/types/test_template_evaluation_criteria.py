"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateEvaluationCriteria``."""

from typing import Literal, TypeAlias, cast

"""<p>How AWS Resilience Hub evaluates the runs of tests that you create from a test template. The value is one of the following:</p> <ul> <li> <p>RTO — the service must recover within its recovery time objective (RTO).</p> </li> <li> <p>SUSTAINED_HEALTH — the service must stay healthy for the whole test run.</p> </li> </ul>"""
TestTemplateEvaluationCriteria: TypeAlias = Literal[
    "RTO",
    "SUSTAINED_HEALTH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestTemplateEvaluationCriteria) -> str:
    return value


def _deserialize_json(data: str) -> TestTemplateEvaluationCriteria:
    return cast(TestTemplateEvaluationCriteria, data)
