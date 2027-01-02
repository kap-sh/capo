"""Generated from Smithy shape ``com.amazonaws.neptunedata#GetMLEndpointOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.ml_config_definition
    import capo_neptunedata.types.ml_resource_definition


class GetMLEndpointOutput(TypedDict, closed=True):
    status: NotRequired["str"]
    """<p>The status of the inference endpoint.</p>"""
    id: NotRequired["str"]
    """<p>The unique identifier of the inference endpoint.</p>"""
    endpoint: NotRequired[
        "capo_neptunedata.types.ml_resource_definition.MlResourceDefinition"
    ]
    """<p>The endpoint definition.</p>"""
    endpoint_config: NotRequired[
        "capo_neptunedata.types.ml_config_definition.MlConfigDefinition"
    ]
    """<p>The endpoint configuration</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMLEndpointOutput:
    out: GetMLEndpointOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("endpoint") is not None:
        import capo_neptunedata.types.ml_resource_definition

        out["endpoint"] = (
            capo_neptunedata.types.ml_resource_definition._deserialize_json(
                data["endpoint"]
            )
        )
    if data.get("endpointConfig") is not None:
        import capo_neptunedata.types.ml_config_definition

        out["endpoint_config"] = (
            capo_neptunedata.types.ml_config_definition._deserialize_json(
                data["endpointConfig"]
            )
        )
    return out
