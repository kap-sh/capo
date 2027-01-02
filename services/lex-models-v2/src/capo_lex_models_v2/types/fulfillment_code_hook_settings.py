"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#FulfillmentCodeHookSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.boolean
    import capo_lex_models_v2.types.boxed_boolean
    import capo_lex_models_v2.types.fulfillment_updates_specification
    import capo_lex_models_v2.types.post_fulfillment_status_specification


class FulfillmentCodeHookSettings(TypedDict, closed=True):
    enabled: "capo_lex_models_v2.types.boolean.Boolean"
    """<p>Indicates whether a Lambda function should be invoked to fulfill a specific intent.</p>"""
    post_fulfillment_status_specification: NotRequired[
        "capo_lex_models_v2.types.post_fulfillment_status_specification.PostFulfillmentStatusSpecification"
    ]
    """<p>Provides settings for messages sent to the user for after the Lambda fulfillment function completes. Post-fulfillment messages can be sent for both streaming and non-streaming conversations.</p>"""
    fulfillment_updates_specification: NotRequired[
        "capo_lex_models_v2.types.fulfillment_updates_specification.FulfillmentUpdatesSpecification"
    ]
    """<p>Provides settings for update messages sent to the user for long-running Lambda fulfillment functions. Fulfillment updates can be used only with streaming conversations.</p>"""
    active: NotRequired["capo_lex_models_v2.types.boxed_boolean.BoxedBoolean"]
    """<p>Determines whether the fulfillment code hook is used. When <code>active</code> is false, the code hook doesn't run.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FulfillmentCodeHookSettings) -> dict:
    out: dict = {}
    out["enabled"] = value.get("enabled", False)
    if "post_fulfillment_status_specification" in value:
        import capo_lex_models_v2.types.post_fulfillment_status_specification

        out["postFulfillmentStatusSpecification"] = (
            capo_lex_models_v2.types.post_fulfillment_status_specification._serialize_json(
                value["post_fulfillment_status_specification"]
            )
        )
    if "fulfillment_updates_specification" in value:
        import capo_lex_models_v2.types.fulfillment_updates_specification

        out["fulfillmentUpdatesSpecification"] = (
            capo_lex_models_v2.types.fulfillment_updates_specification._serialize_json(
                value["fulfillment_updates_specification"]
            )
        )
    if "active" in value:
        out["active"] = value["active"]
    return out


def _deserialize_json(data: dict) -> FulfillmentCodeHookSettings:
    out: FulfillmentCodeHookSettings = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    else:
        out["enabled"] = False
    if data.get("postFulfillmentStatusSpecification") is not None:
        import capo_lex_models_v2.types.post_fulfillment_status_specification

        out["post_fulfillment_status_specification"] = (
            capo_lex_models_v2.types.post_fulfillment_status_specification._deserialize_json(
                data["postFulfillmentStatusSpecification"]
            )
        )
    if data.get("fulfillmentUpdatesSpecification") is not None:
        import capo_lex_models_v2.types.fulfillment_updates_specification

        out["fulfillment_updates_specification"] = (
            capo_lex_models_v2.types.fulfillment_updates_specification._deserialize_json(
                data["fulfillmentUpdatesSpecification"]
            )
        )
    if data.get("active") is not None:
        out["active"] = data["active"]
    return out
