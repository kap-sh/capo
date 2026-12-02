"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchOpportunityQuality``."""

from typing_extensions import NotRequired, TypedDict


class OpportunitySearchOpportunityQuality(TypedDict, closed=True):
    score: NotRequired["int"]
    """<p>A deal quality score (0-100) assigned to the opportunity.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchOpportunityQuality) -> dict:
    out: dict = {}
    if "score" in value:
        out["Score"] = value["score"]
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchOpportunityQuality:
    out: OpportunitySearchOpportunityQuality = {}  # type: ignore[typeddict-item]
    if data.get("Score") is not None:
        out["score"] = data["Score"]
    return out
