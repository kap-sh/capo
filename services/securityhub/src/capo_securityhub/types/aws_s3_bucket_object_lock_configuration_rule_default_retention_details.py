"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketObjectLockConfigurationRuleDefaultRetentionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsS3BucketObjectLockConfigurationRuleDefaultRetentionDetails(
    TypedDict, closed=True
):
    days: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The number of days that you want to specify for the default retention period. </p>"""
    mode: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The default Object Lock retention mode you want to apply to new objects placed in the specified bucket. </p>"""
    years: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The number of years that you want to specify for the default retention period. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsS3BucketObjectLockConfigurationRuleDefaultRetentionDetails,
) -> dict:
    out: dict = {}
    if "days" in value:
        out["Days"] = value["days"]
    if "mode" in value:
        out["Mode"] = value["mode"]
    if "years" in value:
        out["Years"] = value["years"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsS3BucketObjectLockConfigurationRuleDefaultRetentionDetails:
    out: AwsS3BucketObjectLockConfigurationRuleDefaultRetentionDetails = {}  # type: ignore[typeddict-item]
    if data.get("Days") is not None:
        out["days"] = data["Days"]
    if data.get("Mode") is not None:
        out["mode"] = data["Mode"]
    if data.get("Years") is not None:
        out["years"] = data["Years"]
    return out
