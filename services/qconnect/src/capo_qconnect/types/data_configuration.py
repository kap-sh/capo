"""Generated from Smithy shape ``com.amazonaws.qconnect#DataConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.context_fulfillment_configuration
    import capo_qconnect.types.context_fulfillment_timing


class DataConfiguration(TypedDict, closed=True):
    context_fulfillment_timing: (
        "capo_qconnect.types.context_fulfillment_timing.ContextFulfillmentTiming"
    )
    """<p>When the context is hydrated. Context can be hydrated once when the session is initialized, or before each turn.</p>"""
    context_fulfillment_configuration: "capo_qconnect.types.context_fulfillment_configuration.ContextFulfillmentConfiguration"
    """<p>How the context is fetched.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DataConfiguration) -> dict:
    out: dict = {}
    out["contextFulfillmentTiming"] = value["context_fulfillment_timing"]
    import capo_qconnect.types.context_fulfillment_configuration

    out["contextFulfillmentConfiguration"] = (
        capo_qconnect.types.context_fulfillment_configuration._serialize_json(
            value["context_fulfillment_configuration"]
        )
    )
    return out


def _deserialize_json(data: dict) -> DataConfiguration:
    out: DataConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("contextFulfillmentTiming") is not None:
        out["context_fulfillment_timing"] = data["contextFulfillmentTiming"]
    else:
        out["context_fulfillment_timing"] = ""
    if data.get("contextFulfillmentConfiguration") is not None:
        import capo_qconnect.types.context_fulfillment_configuration

        out["context_fulfillment_configuration"] = (
            capo_qconnect.types.context_fulfillment_configuration._deserialize_json(
                data["contextFulfillmentConfiguration"]
            )
        )
    else:
        out["context_fulfillment_configuration"] = {"$unknown": {"name": ""}}
    return out
