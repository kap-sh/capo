"""Generated from Smithy shape ``com.amazonaws.continuum#ListPackageDecisionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.next_token
    import capo_continuum.types.package_decision_summary_list


class ListPackageDecisionsResponse(TypedDict, closed=True):
    decisions: (
        "capo_continuum.types.package_decision_summary_list.PackageDecisionSummaryList"
    )
    """<p>The decisions, newest first.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token to pass in the next call to get the next page of decisions. Absent when there are no more decisions.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPackageDecisionsResponse) -> dict:
    out: dict = {}
    import capo_continuum.types.package_decision_summary_list

    out["decisions"] = (
        capo_continuum.types.package_decision_summary_list.serialize_json(
            value["decisions"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListPackageDecisionsResponse:
    out: ListPackageDecisionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("decisions") is not None:
        import capo_continuum.types.package_decision_summary_list

        out["decisions"] = (
            capo_continuum.types.package_decision_summary_list.deserialize_json(
                data["decisions"]
            )
        )
    else:
        out["decisions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
