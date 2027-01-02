"""Generated from Smithy shape ``com.amazonaws.omics#ListConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.configuration_list
    import capo_omics.types.configuration_list_token


class ListConfigurationsResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.configuration_list.ConfigurationList"]
    """<p>List of configuration items.</p>"""
    next_token: NotRequired[
        "capo_omics.types.configuration_list_token.ConfigurationListToken"
    ]
    """<p>Token for retrieving next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationsResponse:
    out: ListConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.configuration_list

        out["items"] = capo_omics.types.configuration_list._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
