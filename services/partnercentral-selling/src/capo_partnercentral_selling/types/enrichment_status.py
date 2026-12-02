"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EnrichmentStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The enrichment status of a customer account.</p>"""
EnrichmentStatus: TypeAlias = Literal[
    "PENDING",
    "ENRICHED",
    "NO_MATCH_FOUND",
    "ACTION_REQUIRED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EnrichmentStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> EnrichmentStatus:
    return cast(EnrichmentStatus, data)
