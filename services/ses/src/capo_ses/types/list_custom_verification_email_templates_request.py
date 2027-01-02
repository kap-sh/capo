"""Generated from Smithy shape ``com.amazonaws.ses#ListCustomVerificationEmailTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.max_results
    import capo_ses.types.next_token


class ListCustomVerificationEmailTemplatesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ses.types.next_token.NextToken"]
    """<p>An array the contains the name and creation time stamp for each template in your Amazon SES account.</p>"""
    max_results: NotRequired["capo_ses.types.max_results.MaxResults"]
    """<p>The maximum number of custom verification email templates to return. This value must be at least 1 and less than or equal to 50. If you do not specify a value, or if you specify a value less than 1 or greater than 50, the operation returns up to 50 results.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListCustomVerificationEmailTemplatesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
