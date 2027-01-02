"""Generated from Smithy shape ``com.amazonaws.groundstation#ListConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.config_list
    import capo_groundstation.types.pagination_token


class ListConfigsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_groundstation.types.pagination_token.PaginationToken"]
    """<p>Next token returned in the response of a previous <code>ListConfigs</code> call. Used to get the next page of results.</p>"""
    config_list: NotRequired["capo_groundstation.types.config_list.ConfigList"]
    """<p>List of <code>Config</code> items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigsResponse:
    out: ListConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("configList") is not None:
        import capo_groundstation.types.config_list

        out["config_list"] = capo_groundstation.types.config_list._deserialize_json(
            data["configList"]
        )
    return out
