"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SearchThingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.next_token
    import capo_iotthingsgraph.types.things


class SearchThingsResponse(TypedDict, closed=True):
    things: NotRequired["capo_iotthingsgraph.types.things.Things"]
    """<p>An array of things in the result set.</p>"""
    next_token: NotRequired["capo_iotthingsgraph.types.next_token.NextToken"]
    """<p>The string to specify as <code>nextToken</code> when you request the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchThingsResponse:
    out: SearchThingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("things") is not None:
        import capo_iotthingsgraph.types.things

        out["things"] = capo_iotthingsgraph.types.things._deserialize_aws_json_1_1(
            data["things"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
