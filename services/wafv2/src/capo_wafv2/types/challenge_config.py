"""Generated from Smithy shape ``com.amazonaws.wafv2#ChallengeConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.immunity_time_property


class ChallengeConfig(TypedDict, closed=True):
    immunity_time_property: NotRequired[
        "capo_wafv2.types.immunity_time_property.ImmunityTimeProperty"
    ]
    """<p>Determines how long a challenge timestamp in the token remains valid after the client successfully responds to a challenge. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ChallengeConfig) -> dict:
    out: dict = {}
    if "immunity_time_property" in value:
        import capo_wafv2.types.immunity_time_property

        out["ImmunityTimeProperty"] = (
            capo_wafv2.types.immunity_time_property._serialize_aws_json_1_1(
                value["immunity_time_property"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ChallengeConfig:
    out: ChallengeConfig = {}  # type: ignore[typeddict-item]
    if data.get("ImmunityTimeProperty") is not None:
        import capo_wafv2.types.immunity_time_property

        out["immunity_time_property"] = (
            capo_wafv2.types.immunity_time_property._deserialize_aws_json_1_1(
                data["ImmunityTimeProperty"]
            )
        )
    return out
