"""Generated from Smithy shape ``com.amazonaws.codedeploy#ListGitHubAccountTokenNamesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.next_token


class ListGitHubAccountTokenNamesInput(TypedDict, closed=True):
    next_token: NotRequired["capo_codedeploy.types.next_token.NextToken"]
    """<p>An identifier returned from the previous <code>ListGitHubAccountTokenNames</code> call. It can be used to return the next set of names in the list. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListGitHubAccountTokenNamesInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListGitHubAccountTokenNamesInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
