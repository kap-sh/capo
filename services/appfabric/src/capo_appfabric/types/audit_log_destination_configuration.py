"""Generated from Smithy shape ``com.amazonaws.appfabric#AuditLogDestinationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appfabric.types.destination


class AuditLogDestinationConfiguration(TypedDict, closed=True):
    destination: "capo_appfabric.types.destination.Destination"
    """<p>Contains information about an audit log destination.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AuditLogDestinationConfiguration) -> dict:
    out: dict = {}
    import capo_appfabric.types.destination

    out["destination"] = capo_appfabric.types.destination._serialize_json(
        value["destination"]
    )
    return out


def _deserialize_json(data: dict) -> AuditLogDestinationConfiguration:
    out: AuditLogDestinationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("destination") is not None:
        import capo_appfabric.types.destination

        out["destination"] = capo_appfabric.types.destination._deserialize_json(
            data["destination"]
        )
    else:
        out["destination"] = {"$unknown": {"name": ""}}
    return out
