"""Generated from Smithy shape ``com.amazonaws.iot#ListThingPrincipalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.principals


class ListThingPrincipalsResponse(TypedDict, closed=True):
    principals: NotRequired["capo_iot.types.principals.Principals"]
    """<p>The principals associated with the thing.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThingPrincipalsResponse:
    out: ListThingPrincipalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("principals") is not None:
        import capo_iot.types.principals

        out["principals"] = capo_iot.types.principals._deserialize_json(
            data["principals"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
