"""Generated from Smithy shape ``com.amazonaws.drs#StartSourceNetworkReplicationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.source_network


class StartSourceNetworkReplicationResponse(TypedDict, closed=True):
    source_network: NotRequired["capo_drs.types.source_network.SourceNetwork"]
    """<p>Source Network which was requested for replication.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartSourceNetworkReplicationResponse:
    out: StartSourceNetworkReplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("sourceNetwork") is not None:
        import capo_drs.types.source_network

        out["source_network"] = capo_drs.types.source_network._deserialize_json(
            data["sourceNetwork"]
        )
    return out


def _redact_sensitive(value: StartSourceNetworkReplicationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source_network" in value:
        import capo_drs.types.source_network

        out["source_network"] = capo_drs.types.source_network._redact_sensitive(
            value["source_network"]
        )
    return out
