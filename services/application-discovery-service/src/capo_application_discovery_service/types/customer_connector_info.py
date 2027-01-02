"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#CustomerConnectorInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.integer


class CustomerConnectorInfo(TypedDict, closed=True):
    active_connectors: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of active discovery connectors.</p>"""
    healthy_connectors: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of healthy discovery connectors.</p>"""
    black_listed_connectors: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of blacklisted discovery connectors.</p>"""
    shutdown_connectors: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of discovery connectors with status SHUTDOWN,</p>"""
    unhealthy_connectors: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of unhealthy discovery connectors.</p>"""
    total_connectors: "capo_application_discovery_service.types.integer.Integer"
    """<p>Total number of discovery connectors.</p>"""
    unknown_connectors: "capo_application_discovery_service.types.integer.Integer"
    """<p>Number of unknown discovery connectors.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CustomerConnectorInfo:
    out: CustomerConnectorInfo = {}  # type: ignore[typeddict-item]
    if data.get("activeConnectors") is not None:
        out["active_connectors"] = data["activeConnectors"]
    else:
        out["active_connectors"] = 0
    if data.get("healthyConnectors") is not None:
        out["healthy_connectors"] = data["healthyConnectors"]
    else:
        out["healthy_connectors"] = 0
    if data.get("blackListedConnectors") is not None:
        out["black_listed_connectors"] = data["blackListedConnectors"]
    else:
        out["black_listed_connectors"] = 0
    if data.get("shutdownConnectors") is not None:
        out["shutdown_connectors"] = data["shutdownConnectors"]
    else:
        out["shutdown_connectors"] = 0
    if data.get("unhealthyConnectors") is not None:
        out["unhealthy_connectors"] = data["unhealthyConnectors"]
    else:
        out["unhealthy_connectors"] = 0
    if data.get("totalConnectors") is not None:
        out["total_connectors"] = data["totalConnectors"]
    else:
        out["total_connectors"] = 0
    if data.get("unknownConnectors") is not None:
        out["unknown_connectors"] = data["unknownConnectors"]
    else:
        out["unknown_connectors"] = 0
    return out
