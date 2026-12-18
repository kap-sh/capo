"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeOAuthClientApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.o_auth_client_application_id


class DescribeOAuthClientApplicationRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The Amazon Web Services account ID.</p>"""
    o_auth_client_application_id: (
        "capo_quicksight.types.o_auth_client_application_id.OAuthClientApplicationId"
    )
    """<p>The ID of the OAuthClientApplication that you want to describe.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeOAuthClientApplicationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeOAuthClientApplicationRequest:
    out: DescribeOAuthClientApplicationRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("OAuthClientApplicationId") is not None:
        out["o_auth_client_application_id"] = data["OAuthClientApplicationId"]
    else:
        out["o_auth_client_application_id"] = ""
    return out
