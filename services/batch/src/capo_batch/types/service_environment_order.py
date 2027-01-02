"""Generated from Smithy shape ``com.amazonaws.batch#ServiceEnvironmentOrder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.string


class ServiceEnvironmentOrder(TypedDict, closed=True):
    order: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The order of the service environment. Job queues with a higher priority are evaluated first when associated with the same service environment.</p>"""
    service_environment: NotRequired["capo_batch.types.string.String"]
    """<p>The name or ARN of the service environment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceEnvironmentOrder) -> dict:
    out: dict = {}
    if "order" in value:
        out["order"] = value["order"]
    if "service_environment" in value:
        out["serviceEnvironment"] = value["service_environment"]
    return out


def _deserialize_json(data: dict) -> ServiceEnvironmentOrder:
    out: ServiceEnvironmentOrder = {}  # type: ignore[typeddict-item]
    if data.get("order") is not None:
        out["order"] = data["order"]
    if data.get("serviceEnvironment") is not None:
        out["service_environment"] = data["serviceEnvironment"]
    return out
