"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AdministrativeOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.description
    import capo_elastic_load_balancing_v2.types.target_administrative_override_reason_enum
    import capo_elastic_load_balancing_v2.types.target_administrative_override_state_enum


class AdministrativeOverride(TypedDict, closed=True):
    state: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_administrative_override_state_enum.TargetAdministrativeOverrideStateEnum"
    ]
    """<p>The state of the override.</p>"""
    reason: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_administrative_override_reason_enum.TargetAdministrativeOverrideReasonEnum"
    ]
    """<p>The reason code for the state.</p>"""
    description: NotRequired[
        "capo_elastic_load_balancing_v2.types.description.Description"
    ]
    """<p>A description of the override state that provides additional details.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AdministrativeOverride:
    out: AdministrativeOverride = {}  # type: ignore[typeddict-item]
    child_state = el.find("State")
    if child_state is not None:
        import capo_elastic_load_balancing_v2.types.target_administrative_override_state_enum

        out["state"] = (
            capo_elastic_load_balancing_v2.types.target_administrative_override_state_enum._deserialize_query(
                child_state
            )
        )
    child_reason = el.find("Reason")
    if child_reason is not None:
        import capo_elastic_load_balancing_v2.types.target_administrative_override_reason_enum

        out["reason"] = (
            capo_elastic_load_balancing_v2.types.target_administrative_override_reason_enum._deserialize_query(
                child_reason
            )
        )
    child_description = el.find("Description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    return out
