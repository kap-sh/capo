"""Generated from Smithy shape ``com.amazonaws.lambda#AliasRoutingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda.types.additional_version_weights


class AliasRoutingConfiguration(TypedDict, closed=True):
    additional_version_weights: NotRequired[
        "capo_lambda.types.additional_version_weights.AdditionalVersionWeights"
    ]
    """<p>The second version, and the percentage of traffic that's routed to it.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AliasRoutingConfiguration) -> dict:
    out: dict = {}
    if "additional_version_weights" in value:
        import capo_lambda.types.additional_version_weights

        out["AdditionalVersionWeights"] = (
            capo_lambda.types.additional_version_weights._serialize_json(
                value["additional_version_weights"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AliasRoutingConfiguration:
    out: AliasRoutingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AdditionalVersionWeights") is not None:
        import capo_lambda.types.additional_version_weights

        out["additional_version_weights"] = (
            capo_lambda.types.additional_version_weights._deserialize_json(
                data["AdditionalVersionWeights"]
            )
        )
    return out
