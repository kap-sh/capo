"""Generated from Smithy shape ``com.amazonaws.assurance#StartResourceActivitiesQueryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.resource_activities_query_id


class StartResourceActivitiesQueryOutput(TypedDict, closed=True):
    query_id: (
        "capo_assurance.types.resource_activities_query_id.ResourceActivitiesQueryId"
    )
    """<p>The ID of the query. Pass it to <code>GetResourceActivitiesQueryResults</code> to get the status and results of the query. The ID doesn't give access to the results.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartResourceActivitiesQueryOutput) -> dict:
    out: dict = {}
    out["queryId"] = value["query_id"]
    return out


def deserialize_cbor(data: dict) -> StartResourceActivitiesQueryOutput:
    out: StartResourceActivitiesQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("queryId") is not None:
        out["query_id"] = data["queryId"]
    else:
        out["query_id"] = ""
    return out
