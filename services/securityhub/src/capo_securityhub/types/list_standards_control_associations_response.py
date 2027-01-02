"""Generated from Smithy shape ``com.amazonaws.securityhub#ListStandardsControlAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.standards_control_association_summaries


class ListStandardsControlAssociationsResponse(TypedDict, closed=True):
    standards_control_association_summaries: NotRequired[
        "capo_securityhub.types.standards_control_association_summaries.StandardsControlAssociationSummaries"
    ]
    """<p> An array that provides the enablement status and other details for each security control that applies to each enabled standard. </p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p> A pagination parameter that's included in the response only if it was included in the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListStandardsControlAssociationsResponse:
    out: ListStandardsControlAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("StandardsControlAssociationSummaries") is not None:
        import capo_securityhub.types.standards_control_association_summaries

        out["standards_control_association_summaries"] = (
            capo_securityhub.types.standards_control_association_summaries._deserialize_json(
                data["StandardsControlAssociationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
