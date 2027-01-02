"""Generated from Smithy shape ``com.amazonaws.iot#ListPrincipalThingsV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.principal_thing_objects


class ListPrincipalThingsV2Response(TypedDict, closed=True):
    principal_thing_objects: NotRequired[
        "capo_iot.types.principal_thing_objects.PrincipalThingObjects"
    ]
    """<p>A list of <code>thingPrincipalObject</code> that represents the principal and the type of relation it has with the thing.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPrincipalThingsV2Response:
    out: ListPrincipalThingsV2Response = {}  # type: ignore[typeddict-item]
    if data.get("principalThingObjects") is not None:
        import capo_iot.types.principal_thing_objects

        out["principal_thing_objects"] = (
            capo_iot.types.principal_thing_objects._deserialize_json(
                data["principalThingObjects"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
