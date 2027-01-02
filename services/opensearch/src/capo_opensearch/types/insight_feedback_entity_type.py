"""Generated from Smithy shape ``com.amazonaws.opensearch#InsightFeedbackEntityType``."""

from typing import Literal, TypeAlias

"""<p>The type of entity for which to submit insight feedback. Possible values are <code>DomainName</code>.</p>"""
InsightFeedbackEntityType: TypeAlias = Literal["DomainName",]


# --- restJson1 ser/de ---
def _serialize_json(value: InsightFeedbackEntityType) -> str:
    return value
