"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListPlanViolationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.next_token
    import capo_amplifygen3.types.plan_violation_list


class ListPlanViolationsResponse(TypedDict, closed=True):
    violations: "capo_amplifygen3.types.plan_violation_list.PlanViolationList"
    """<p>The reasons the account's resources do not fit the target plan. Empty when the account fits the target plan</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>A pagination token to retrieve the next page of results. Absent on the last page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPlanViolationsResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.plan_violation_list

    out["Violations"] = capo_amplifygen3.types.plan_violation_list.serialize_json(
        value["violations"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListPlanViolationsResponse:
    out: ListPlanViolationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Violations") is not None:
        import capo_amplifygen3.types.plan_violation_list

        out["violations"] = capo_amplifygen3.types.plan_violation_list.deserialize_json(
            data["Violations"]
        )
    else:
        out["violations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
