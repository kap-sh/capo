"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListResourceConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.next_token
    import capo_vpc_lattice.types.resource_configuration_summary_list


class ListResourceConfigurationsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_vpc_lattice.types.resource_configuration_summary_list.ResourceConfigurationSummaryList"
    ]
    """<p>Information about the resource configurations.</p>"""
    next_token: NotRequired["capo_vpc_lattice.types.next_token.NextToken"]
    """<p>If there are additional results, a pagination token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListResourceConfigurationsResponse:
    out: ListResourceConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_vpc_lattice.types.resource_configuration_summary_list

        out["items"] = (
            capo_vpc_lattice.types.resource_configuration_summary_list._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
