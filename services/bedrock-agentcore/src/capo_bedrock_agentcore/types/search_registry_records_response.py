"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#SearchRegistryRecordsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.registry_record_summary_list


class SearchRegistryRecordsResponse(TypedDict, closed=True):
    registry_records: "capo_bedrock_agentcore.types.registry_record_summary_list.RegistryRecordSummaryList"
    """<p> The list of registry records that match the search query, ordered by relevance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchRegistryRecordsResponse:
    out: SearchRegistryRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("registryRecords") is not None:
        import capo_bedrock_agentcore.types.registry_record_summary_list

        out["registry_records"] = (
            capo_bedrock_agentcore.types.registry_record_summary_list._deserialize_json(
                data["registryRecords"]
            )
        )
    else:
        out["registry_records"] = []
    return out


def _redact_sensitive(value: SearchRegistryRecordsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "registry_records" in value:
        import capo_bedrock_agentcore.types.registry_record_summary_list

        out["registry_records"] = (
            capo_bedrock_agentcore.types.registry_record_summary_list._redact_sensitive(
                value["registry_records"]
            )
        )
    return out
