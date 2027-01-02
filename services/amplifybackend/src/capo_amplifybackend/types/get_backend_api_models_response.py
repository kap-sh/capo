"""Generated from Smithy shape ``com.amazonaws.amplifybackend#GetBackendAPIModelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string
    import capo_amplifybackend.types.status


class GetBackendAPIModelsResponse(TypedDict, closed=True):
    models: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>Stringified JSON of the datastore model.</p>"""
    status: NotRequired["capo_amplifybackend.types.status.Status"]
    """<p>The current status of the request.</p>"""
    model_introspection_schema: NotRequired[
        "capo_amplifybackend.types.__string.__string"
    ]
    """<p>Stringified JSON of the model introspection schema for an existing backend API resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBackendAPIModelsResponse:
    out: GetBackendAPIModelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("models") is not None:
        out["models"] = data["models"]
    if data.get("status") is not None:
        import capo_amplifybackend.types.status

        out["status"] = capo_amplifybackend.types.status._deserialize_json(
            data["status"]
        )
    if data.get("modelIntrospectionSchema") is not None:
        out["model_introspection_schema"] = data["modelIntrospectionSchema"]
    return out
