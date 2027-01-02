"""Generated from Smithy shape ``com.amazonaws.continuum#DisassociateCollectorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.association_collector_arn
    import capo_continuum.types.environment_id


class DisassociateCollectorInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    collector_arn: (
        "capo_continuum.types.association_collector_arn.AssociationCollectorArn"
    )
    """<p>The Amazon Resource Name (ARN) of the collector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateCollectorInput) -> dict:
    out: dict = {}
    out["collectorArn"] = value["collector_arn"]
    return out
