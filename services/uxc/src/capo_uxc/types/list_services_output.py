"""Generated from Smithy shape ``com.amazonaws.uxc#ListServicesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_uxc.types.next_token
    import capo_uxc.types.service_list


class ListServicesOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_uxc.types.next_token.NextToken"]
    """<p>The token for retrieving the next page of results. This value is <code>null</code> when no more results are available.</p>"""
    services: NotRequired["capo_uxc.types.service_list.ServiceList"]
    """<p>The list of available Amazon Web Services service identifiers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListServicesOutput:
    out: ListServicesOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("services") is not None:
        import capo_uxc.types.service_list

        out["services"] = capo_uxc.types.service_list._deserialize_json(
            data["services"]
        )
    return out
