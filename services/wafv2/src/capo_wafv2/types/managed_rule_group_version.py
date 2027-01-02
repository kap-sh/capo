"""Generated from Smithy shape ``com.amazonaws.wafv2#ManagedRuleGroupVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.timestamp
    import capo_wafv2.types.version_key_string


class ManagedRuleGroupVersion(TypedDict, closed=True):
    name: NotRequired["capo_wafv2.types.version_key_string.VersionKeyString"]
    """<p>The version name. </p>"""
    last_update_timestamp: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The date and time that the managed rule group owner updated the rule group version information. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ManagedRuleGroupVersion:
    out: ManagedRuleGroupVersion = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("LastUpdateTimestamp") is not None:
        import capo_wafv2.types.timestamp

        out["last_update_timestamp"] = (
            capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
                data["LastUpdateTimestamp"]
            )
        )
    return out
