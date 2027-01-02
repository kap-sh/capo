"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CompetitorName``."""

from typing import Literal, TypeAlias, cast

"""<p>The name of a competitor of the opportunity.</p>"""
CompetitorName: TypeAlias = Literal[
    "Oracle Cloud",
    "On-Prem",
    "Co-location",
    "Akamai",
    "AliCloud",
    "Google Cloud Platform",
    "IBM Softlayer",
    "Microsoft Azure",
    "Other- Cost Optimization",
    "No Competition",
    "*Other",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CompetitorName) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> CompetitorName:
    return cast(CompetitorName, data)
