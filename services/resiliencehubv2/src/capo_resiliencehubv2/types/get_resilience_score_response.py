"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#GetResilienceScoreResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.resilience_score


class GetResilienceScoreResponse(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    """<p>The ARN of the service.</p>"""
    resilience_score: NotRequired[
        "capo_resiliencehubv2.types.resilience_score.ResilienceScore"
    ]
    """<p>The resilience score of the service.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetResilienceScoreResponse) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    if "resilience_score" in value:
        import capo_resiliencehubv2.types.resilience_score

        out["resilienceScore"] = (
            capo_resiliencehubv2.types.resilience_score.serialize_json(
                value["resilience_score"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetResilienceScoreResponse:
    out: GetResilienceScoreResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceArn") is not None:
        out["service_arn"] = data["serviceArn"]
    else:
        out["service_arn"] = ""
    if data.get("resilienceScore") is not None:
        import capo_resiliencehubv2.types.resilience_score

        out["resilience_score"] = (
            capo_resiliencehubv2.types.resilience_score.deserialize_json(
                data["resilienceScore"]
            )
        )
    return out
