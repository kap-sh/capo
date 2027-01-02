"""Generated from Smithy shape ``com.amazonaws.securityhub#GetFindingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_security_finding_list
    import capo_securityhub.types.next_token


class GetFindingsResponse(TypedDict, closed=True):
    findings: NotRequired[
        "capo_securityhub.types.aws_security_finding_list.AwsSecurityFindingList"
    ]
    """<p>The findings that matched the filters specified in the request.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFindingsResponse:
    out: GetFindingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Findings") is not None:
        import capo_securityhub.types.aws_security_finding_list

        out["findings"] = (
            capo_securityhub.types.aws_security_finding_list._deserialize_json(
                data["Findings"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
