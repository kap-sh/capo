"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#CreateServiceFunctionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_function


class CreateServiceFunctionResponse(TypedDict, closed=True):
    service_function: "capo_resiliencehubv2.types.service_function.ServiceFunction"
    """<p>The created service function.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateServiceFunctionResponse:
    out: CreateServiceFunctionResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceFunction") is not None:
        import capo_resiliencehubv2.types.service_function

        out["service_function"] = (
            capo_resiliencehubv2.types.service_function._deserialize_json(
                data["serviceFunction"]
            )
        )
    else:
        raise DeserializationError(
            "CreateServiceFunctionResponse.service_function required"
        )
    return out
