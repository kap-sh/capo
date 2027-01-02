"""Generated from Smithy shape ``com.amazonaws.servicediscovery#CreateServiceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.service


class CreateServiceResponse(TypedDict, closed=True):
    service: NotRequired["capo_servicediscovery.types.service.Service"]
    """<p>A complex type that contains information about the new service.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateServiceResponse:
    out: CreateServiceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Service") is not None:
        import capo_servicediscovery.types.service

        out["service"] = capo_servicediscovery.types.service._deserialize_aws_json_1_1(
            data["Service"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateServiceResponse:
    out: CreateServiceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Service") is not None:
        import capo_servicediscovery.types.service

        out["service"] = capo_servicediscovery.types.service._deserialize_cbor(
            data["Service"]
        )
    return out
