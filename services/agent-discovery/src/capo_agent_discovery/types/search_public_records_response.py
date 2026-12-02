"""Generated from Smithy shape ``com.amazonaws.agentdiscovery#SearchPublicRecordsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_discovery.types.next_token
    import capo_agent_discovery.types.public_record_list


class SearchPublicRecordsResponse(TypedDict, closed=True):
    records: "capo_agent_discovery.types.public_record_list.PublicRecordList"
    """The records that match the search, most relevant first."""
    next_token: NotRequired["capo_agent_discovery.types.next_token.nextToken"]
    """The token to pass in a later request to get the next page of results. Absent when there are no more results."""


# --- restJson1 ser/de ---
def serialize_json(value: SearchPublicRecordsResponse) -> dict:
    out: dict = {}
    import capo_agent_discovery.types.public_record_list

    out["records"] = capo_agent_discovery.types.public_record_list.serialize_json(
        value["records"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchPublicRecordsResponse:
    out: SearchPublicRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("records") is not None:
        import capo_agent_discovery.types.public_record_list

        out["records"] = capo_agent_discovery.types.public_record_list.deserialize_json(
            data["records"]
        )
    else:
        out["records"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
