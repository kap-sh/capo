"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#ListIdentityPoolsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.pagination_key
    import capo_cognito_identity.types.query_limit


class ListIdentityPoolsInput(TypedDict, closed=True):
    max_results: "capo_cognito_identity.types.query_limit.QueryLimit"
    """<p>The maximum number of identities to return.</p>"""
    next_token: NotRequired["capo_cognito_identity.types.pagination_key.PaginationKey"]
    """<p>A pagination token.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListIdentityPoolsInput) -> dict:
    out: dict = {}
    out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
