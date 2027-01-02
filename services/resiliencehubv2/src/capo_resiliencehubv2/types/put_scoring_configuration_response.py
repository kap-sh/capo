"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#PutScoringConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.scoring_configuration


class PutScoringConfigurationResponse(TypedDict, closed=True):
    scoring_configuration: (
        "capo_resiliencehubv2.types.scoring_configuration.ScoringConfiguration"
    )
    """<p>The saved scoring configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutScoringConfigurationResponse:
    out: PutScoringConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("scoringConfiguration") is not None:
        import capo_resiliencehubv2.types.scoring_configuration

        out["scoring_configuration"] = (
            capo_resiliencehubv2.types.scoring_configuration._deserialize_json(
                data["scoringConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "PutScoringConfigurationResponse.scoring_configuration required"
        )
    return out
