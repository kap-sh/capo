"""Generated from Smithy shape ``com.amazonaws.securityhub#DescribeStandardsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.standards


class DescribeStandardsResponse(TypedDict, closed=True):
    standards: NotRequired["capo_securityhub.types.standards.Standards"]
    """<p>A list of available standards.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeStandardsResponse:
    out: DescribeStandardsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Standards") is not None:
        import capo_securityhub.types.standards

        out["standards"] = capo_securityhub.types.standards._deserialize_json(
            data["Standards"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
