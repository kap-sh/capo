"""Generated from Smithy shape ``com.amazonaws.securityhub#GetFindingsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.ocsf_findings_list


class GetFindingsV2Response(TypedDict, closed=True):
    findings: NotRequired["capo_securityhub.types.ocsf_findings_list.OcsfFindingsList"]
    """<p>An array of security findings returned by the operation.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFindingsV2Response:
    out: GetFindingsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("Findings") is not None:
        import capo_securityhub.types.ocsf_findings_list

        out["findings"] = capo_securityhub.types.ocsf_findings_list._deserialize_json(
            data["Findings"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
