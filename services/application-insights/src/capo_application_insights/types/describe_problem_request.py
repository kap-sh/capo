"""Generated from Smithy shape ``com.amazonaws.applicationinsights#DescribeProblemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.account_id
    import capo_application_insights.types.problem_id


class DescribeProblemRequest(TypedDict, closed=True):
    problem_id: "capo_application_insights.types.problem_id.ProblemId"
    """<p>The ID of the problem.</p>"""
    account_id: NotRequired["capo_application_insights.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID for the owner of the resource group affected by the problem.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeProblemRequest) -> dict:
    out: dict = {}
    out["ProblemId"] = value["problem_id"]
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeProblemRequest) -> dict:
    out: dict = {}
    out["ProblemId"] = value["problem_id"]
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    return out
