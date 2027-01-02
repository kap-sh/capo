"""Generated from Smithy shape ``com.amazonaws.kendra#Correction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.integer
    import capo_kendra.types.string


class Correction(TypedDict, closed=True):
    begin_offset: NotRequired["capo_kendra.types.integer.Integer"]
    """<p>The zero-based location in the response string or text where the corrected word starts.</p>"""
    end_offset: NotRequired["capo_kendra.types.integer.Integer"]
    """<p>The zero-based location in the response string or text where the corrected word ends.</p>"""
    term: NotRequired["capo_kendra.types.string.String"]
    """<p>The string or text of a misspelled word in a query.</p>"""
    corrected_term: NotRequired["capo_kendra.types.string.String"]
    """<p>The string or text of a corrected misspelled word in a query.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Correction:
    out: Correction = {}  # type: ignore[typeddict-item]
    if data.get("BeginOffset") is not None:
        out["begin_offset"] = data["BeginOffset"]
    if data.get("EndOffset") is not None:
        out["end_offset"] = data["EndOffset"]
    if data.get("Term") is not None:
        out["term"] = data["Term"]
    if data.get("CorrectedTerm") is not None:
        out["corrected_term"] = data["CorrectedTerm"]
    return out
