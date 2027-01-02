"""Generated from Smithy shape ``com.amazonaws.proton#CreateServiceInstanceOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.service_instance


class CreateServiceInstanceOutput(TypedDict, closed=True):
    service_instance: "capo_proton.types.service_instance.ServiceInstance"
    """<p>The detailed data of the service instance being created.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateServiceInstanceOutput:
    out: CreateServiceInstanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("serviceInstance") is not None:
        import capo_proton.types.service_instance

        out["service_instance"] = (
            capo_proton.types.service_instance._deserialize_aws_json_1_0(
                data["serviceInstance"]
            )
        )
    else:
        raise DeserializationError(
            "CreateServiceInstanceOutput.service_instance required"
        )
    return out


def _redact_sensitive(value: CreateServiceInstanceOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "service_instance" in value:
        import capo_proton.types.service_instance

        out["service_instance"] = capo_proton.types.service_instance._redact_sensitive(
            value["service_instance"]
        )
    return out
