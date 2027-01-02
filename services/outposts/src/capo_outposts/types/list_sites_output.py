"""Generated from Smithy shape ``com.amazonaws.outposts#ListSitesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.site_list_definition
    import capo_outposts.types.token


class ListSitesOutput(TypedDict, closed=True):
    sites: NotRequired["capo_outposts.types.site_list_definition.siteListDefinition"]
    next_token: NotRequired["capo_outposts.types.token.Token"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSitesOutput:
    out: ListSitesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Sites") is not None:
        import capo_outposts.types.site_list_definition

        out["sites"] = capo_outposts.types.site_list_definition._deserialize_json(
            data["Sites"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
