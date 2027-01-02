"""Generated from Smithy shape ``com.amazonaws.customerprofiles#AppflowIntegration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.batches
    import capo_customer_profiles.types.flow_definition


class AppflowIntegration(TypedDict, closed=True):
    flow_definition: "capo_customer_profiles.types.flow_definition.FlowDefinition"
    batches: NotRequired["capo_customer_profiles.types.batches.Batches"]
    """<p>Batches in workflow of type <code>APPFLOW_INTEGRATION</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AppflowIntegration) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.flow_definition

    out["FlowDefinition"] = (
        capo_customer_profiles.types.flow_definition._serialize_json(
            value["flow_definition"]
        )
    )
    if "batches" in value:
        import capo_customer_profiles.types.batches

        out["Batches"] = capo_customer_profiles.types.batches._serialize_json(
            value["batches"]
        )
    return out


def _redact_sensitive(value: AppflowIntegration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "flow_definition" in value:
        out["flow_definition"] = "*** Sensitive Data Redacted ***"
    return out
