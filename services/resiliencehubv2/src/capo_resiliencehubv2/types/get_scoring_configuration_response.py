"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetScoringConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_resiliencehubv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.scoring_configuration


class GetScoringConfigurationResponse(TypedDict, closed=True):
    scoring_configuration: (
        "capo_resiliencehubv2.types.scoring_configuration.ScoringConfiguration"
    )
    """<p>The active scoring configuration for your account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetScoringConfigurationResponse) -> dict:
    out: dict = {}
    import capo_resiliencehubv2.types.scoring_configuration

    out["scoringConfiguration"] = (
        capo_resiliencehubv2.types.scoring_configuration.serialize_json(
            value["scoring_configuration"]
        )
    )
    return out


def deserialize_json(data: dict) -> GetScoringConfigurationResponse:
    out: GetScoringConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("scoringConfiguration") is not None:
        import capo_resiliencehubv2.types.scoring_configuration

        out["scoring_configuration"] = (
            capo_resiliencehubv2.types.scoring_configuration.deserialize_json(
                data["scoringConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetScoringConfigurationResponse.scoring_configuration required"
        )
    return out
