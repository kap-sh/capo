"""Generated from Smithy shape ``com.amazonaws.personalize#TunedHPOParams``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.hyper_parameters


class TunedHPOParams(TypedDict, closed=True):
    algorithm_hyper_parameters: NotRequired[
        "capo_personalize.types.hyper_parameters.HyperParameters"
    ]
    """<p>A list of the hyperparameter values of the best performing model.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TunedHPOParams:
    out: TunedHPOParams = {}  # type: ignore[typeddict-item]
    if data.get("algorithmHyperParameters") is not None:
        import capo_personalize.types.hyper_parameters

        out["algorithm_hyper_parameters"] = (
            capo_personalize.types.hyper_parameters._deserialize_aws_json_1_1(
                data["algorithmHyperParameters"]
            )
        )
    return out
