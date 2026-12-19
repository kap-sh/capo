"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a recommendation. <code>OPEN</code> means the issue is outstanding. <code>PENDING_REVIEW</code> means a proposed action awaits your decision. <code>ACCEPTED</code> and <code>REJECTED</code> record your decision. <code>MONITORING</code> means that Amazon SES is checking whether the change resolves the issue. <code>FIXED</code> means the issue is resolved. <code>REVERTED</code> is reserved.</p>"""
RecommendationStatus: TypeAlias = Literal[
    "OPEN",
    "FIXED",
    "PENDING_REVIEW",
    "ACCEPTED",
    "REJECTED",
    "MONITORING",
    "REVERTED",
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationStatus) -> str:
    return value


def deserialize_json(data: str) -> RecommendationStatus:
    return cast(RecommendationStatus, data)
