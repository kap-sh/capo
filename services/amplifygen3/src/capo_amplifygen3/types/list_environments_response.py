"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListEnvironmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.environment_summary_list
    import capo_amplifygen3.types.next_token


class ListEnvironmentsResponse(TypedDict, closed=True):
    environments: (
        "capo_amplifygen3.types.environment_summary_list.EnvironmentSummaryList"
    )
    """<p>The environments.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListEnvironmentsResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.environment_summary_list

    out["Environments"] = (
        capo_amplifygen3.types.environment_summary_list.serialize_json(
            value["environments"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListEnvironmentsResponse:
    out: ListEnvironmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Environments") is not None:
        import capo_amplifygen3.types.environment_summary_list

        out["environments"] = (
            capo_amplifygen3.types.environment_summary_list.deserialize_json(
                data["Environments"]
            )
        )
    else:
        out["environments"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
