"""Generated from Smithy shape ``com.amazonaws.auditmanager#AWSService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.aws_service_name


class AWSService(TypedDict, closed=True):
    service_name: NotRequired["capo_auditmanager.types.aws_service_name.AWSServiceName"]
    """<p> The name of the Amazon Web Services service. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AWSService) -> dict:
    out: dict = {}
    if "service_name" in value:
        out["serviceName"] = value["service_name"]
    return out


def _deserialize_json(data: dict) -> AWSService:
    out: AWSService = {}  # type: ignore[typeddict-item]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    return out
