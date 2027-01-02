"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RetrievalResultSalesforceLocation``."""

from typing_extensions import NotRequired, TypedDict


class RetrievalResultSalesforceLocation(TypedDict, closed=True):
    url: NotRequired["str"]
    """<p>The Salesforce host URL for the data source location.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievalResultSalesforceLocation:
    out: RetrievalResultSalesforceLocation = {}  # type: ignore[typeddict-item]
    if data.get("url") is not None:
        out["url"] = data["url"]
    return out
