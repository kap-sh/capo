"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#AssessmentSortField``."""

from typing import Literal, TypeAlias

"""<p>The field by which to sort failure mode assessment results.</p>"""
AssessmentSortField: TypeAlias = Literal["STARTED_AT",]


# --- restJson1 ser/de ---
def _serialize_json(value: AssessmentSortField) -> str:
    return value
