"""Generated from Smithy shape ``com.amazonaws.drs#StartReplicationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.source_server


class StartReplicationResponse(TypedDict, closed=True):
    source_server: NotRequired["capo_drs.types.source_server.SourceServer"]
    """<p>The Source Server that this action was targeted on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartReplicationResponse:
    out: StartReplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("sourceServer") is not None:
        import capo_drs.types.source_server

        out["source_server"] = capo_drs.types.source_server._deserialize_json(
            data["sourceServer"]
        )
    return out


def _redact_sensitive(value: StartReplicationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source_server" in value:
        import capo_drs.types.source_server

        out["source_server"] = capo_drs.types.source_server._redact_sensitive(
            value["source_server"]
        )
    return out
