"""Generated from Smithy shape ``com.amazonaws.auditmanager#ListControlInsightsByControlDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.control_insights_metadata
    import capo_auditmanager.types.token


class ListControlInsightsByControlDomainResponse(TypedDict, closed=True):
    control_insights_metadata: NotRequired[
        "capo_auditmanager.types.control_insights_metadata.ControlInsightsMetadata"
    ]
    """<p>The control analytics data that the <code>ListControlInsightsByControlDomain</code> API returned. </p>"""
    next_token: NotRequired["capo_auditmanager.types.token.Token"]
    """<p>The pagination token that's used to fetch the next set of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListControlInsightsByControlDomainResponse:
    out: ListControlInsightsByControlDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("controlInsightsMetadata") is not None:
        import capo_auditmanager.types.control_insights_metadata

        out["control_insights_metadata"] = (
            capo_auditmanager.types.control_insights_metadata._deserialize_json(
                data["controlInsightsMetadata"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
