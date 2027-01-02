"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCodeSecurityScanConfigurationAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_security_scan_configuration_association_summaries
    import capo_inspector2.types.next_token


class ListCodeSecurityScanConfigurationAssociationsResponse(TypedDict, closed=True):
    associations: NotRequired[
        "capo_inspector2.types.code_security_scan_configuration_association_summaries.CodeSecurityScanConfigurationAssociationSummaries"
    ]
    """<p>A list of associations between code repositories and scan configurations.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the <code>NextToken</code> value returned from the previous request to continue listing results after the first page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> ListCodeSecurityScanConfigurationAssociationsResponse:
    out: ListCodeSecurityScanConfigurationAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("associations") is not None:
        import capo_inspector2.types.code_security_scan_configuration_association_summaries

        out["associations"] = (
            capo_inspector2.types.code_security_scan_configuration_association_summaries._deserialize_json(
                data["associations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
