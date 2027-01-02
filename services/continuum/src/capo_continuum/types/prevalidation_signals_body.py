"""Generated from Smithy shape ``com.amazonaws.continuum#PrevalidationSignalsBody``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.issue_artifact_producer_name
    import capo_continuum.types.prevalidation_signals


class PrevalidationSignalsBody(TypedDict, closed=True):
    produced_by: NotRequired[
        "capo_continuum.types.issue_artifact_producer_name.IssueArtifactProducerName"
    ]
    """<p>The produced By.</p>"""
    signals: NotRequired[
        "capo_continuum.types.prevalidation_signals.PrevalidationSignals"
    ]
    """<p>The signals.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PrevalidationSignalsBody:
    out: PrevalidationSignalsBody = {}  # type: ignore[typeddict-item]
    if data.get("producedBy") is not None:
        out["produced_by"] = data["producedBy"]
    if data.get("signals") is not None:
        import capo_continuum.types.prevalidation_signals

        out["signals"] = capo_continuum.types.prevalidation_signals._deserialize_json(
            data["signals"]
        )
    return out
