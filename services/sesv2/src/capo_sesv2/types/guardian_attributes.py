"""Generated from Smithy shape ``com.amazonaws.sesv2#GuardianAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.feature_status
    import capo_sesv2.types.recommendation_action_mode


class GuardianAttributes(TypedDict, closed=True):
    optimized_shared_delivery: NotRequired[
        "capo_sesv2.types.feature_status.FeatureStatus"
    ]
    """<p>Specifies the status of your VDM optimized shared delivery. Can be one of the following:</p> <ul> <li> <p> <code>ENABLED</code> – Amazon SES enables optimized shared delivery for your account.</p> </li> <li> <p> <code>DISABLED</code> – Amazon SES disables optimized shared delivery for your account.</p> </li> </ul>"""
    action_mode: NotRequired[
        "capo_sesv2.types.recommendation_action_mode.RecommendationActionMode"
    ]
    """<p>Eligible accounts can set the action mode for recommendations.</p> <ul> <li> <p> <code>MANUAL</code> – Every change waits for you to accept it.</p> </li> <li> <p> <code>AUTO</code> – Amazon SES applies eligible changes itself.</p> </li> </ul> <p>The default for eligible accounts is <code>MANUAL</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GuardianAttributes) -> dict:
    out: dict = {}
    if "optimized_shared_delivery" in value:
        import capo_sesv2.types.feature_status

        out["OptimizedSharedDelivery"] = (
            capo_sesv2.types.feature_status._serialize_json(
                value["optimized_shared_delivery"]
            )
        )
    if "action_mode" in value:
        import capo_sesv2.types.recommendation_action_mode

        out["ActionMode"] = capo_sesv2.types.recommendation_action_mode._serialize_json(
            value["action_mode"]
        )
    return out


def _deserialize_json(data: dict) -> GuardianAttributes:
    out: GuardianAttributes = {}  # type: ignore[typeddict-item]
    if data.get("OptimizedSharedDelivery") is not None:
        import capo_sesv2.types.feature_status

        out["optimized_shared_delivery"] = (
            capo_sesv2.types.feature_status._deserialize_json(
                data["OptimizedSharedDelivery"]
            )
        )
    if data.get("ActionMode") is not None:
        import capo_sesv2.types.recommendation_action_mode

        out["action_mode"] = (
            capo_sesv2.types.recommendation_action_mode._deserialize_json(
                data["ActionMode"]
            )
        )
    return out
