"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListPlansResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.next_token
    import capo_appmonetization.types.plan_list


class ListPlansResponse(TypedDict, closed=True):
    plans: "capo_appmonetization.types.plan_list.PlanList"
    """The page of plans for the app; each carries the stage it was read from."""
    next_token: NotRequired["capo_appmonetization.types.next_token.NextToken"]
    """An opaque pagination token. Pass the value returned in a response back on the next request to retrieve the following page; absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: ListPlansResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.plan_list

    out["plans"] = capo_appmonetization.types.plan_list.serialize_json(value["plans"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListPlansResponse:
    out: ListPlansResponse = {}  # type: ignore[typeddict-item]
    if data.get("plans") is not None:
        import capo_appmonetization.types.plan_list

        out["plans"] = capo_appmonetization.types.plan_list.deserialize_json(
            data["plans"]
        )
    else:
        out["plans"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
