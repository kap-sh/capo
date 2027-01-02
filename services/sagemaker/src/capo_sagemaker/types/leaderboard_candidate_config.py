"""Generated from Smithy shape ``com.amazonaws.sagemaker#LeaderboardCandidateConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.leaderboard_customer_model_config


class LeaderboardCandidateConfig(TypedDict, closed=True):
    customer_model_config: NotRequired[
        "capo_sagemaker.types.leaderboard_customer_model_config.LeaderboardCustomerModelConfig"
    ]
    """<p>The configuration of a candidate that is one of your models.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LeaderboardCandidateConfig) -> dict:
    out: dict = {}
    if "customer_model_config" in value:
        import capo_sagemaker.types.leaderboard_customer_model_config

        out["CustomerModelConfig"] = (
            capo_sagemaker.types.leaderboard_customer_model_config._serialize_aws_json_1_1(
                value["customer_model_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LeaderboardCandidateConfig:
    out: LeaderboardCandidateConfig = {}  # type: ignore[typeddict-item]
    if data.get("CustomerModelConfig") is not None:
        import capo_sagemaker.types.leaderboard_customer_model_config

        out["customer_model_config"] = (
            capo_sagemaker.types.leaderboard_customer_model_config._deserialize_aws_json_1_1(
                data["CustomerModelConfig"]
            )
        )
    return out
