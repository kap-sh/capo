"""Generated from Smithy shape ``com.amazonaws.budgets#DescribeBudgetsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.budgets
    import capo_budgets.types.generic_string


class DescribeBudgetsResponse(TypedDict, closed=True):
    budgets: NotRequired["capo_budgets.types.budgets.Budgets"]
    """<p>A list of budgets.</p>"""
    next_token: NotRequired["capo_budgets.types.generic_string.GenericString"]
    """<p>The pagination token in the service response that indicates the next set of results that you can retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeBudgetsResponse) -> dict:
    out: dict = {}
    if "budgets" in value:
        import capo_budgets.types.budgets

        out["Budgets"] = capo_budgets.types.budgets.serialize_aws_json_1_1(
            value["budgets"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeBudgetsResponse:
    out: DescribeBudgetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Budgets") is not None:
        import capo_budgets.types.budgets

        out["budgets"] = capo_budgets.types.budgets.deserialize_aws_json_1_1(
            data["Budgets"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: DescribeBudgetsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "budgets" in value:
        import capo_budgets.types.budgets

        out["budgets"] = capo_budgets.types.budgets.redact_sensitive(value["budgets"])
    return out
