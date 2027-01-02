"""Generated from Smithy shape ``com.amazonaws.health#ServiceLifecycleFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.service


class ServiceLifecycleFilter(TypedDict, closed=True):
    service: NotRequired["capo_health.types.service.service"]
    """<p>The Amazon Web Services service name to filter by.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceLifecycleFilter) -> dict:
    out: dict = {}
    if "service" in value:
        out["service"] = value["service"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceLifecycleFilter) -> dict:
    out: dict = {}
    if "service" in value:
        out["service"] = value["service"]
    return out
