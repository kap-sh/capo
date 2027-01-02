"""Generated from Smithy shape ``com.amazonaws.wafv2#PublishedVersions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.managed_rule_set_version
    import capo_wafv2.types.version_key_string

PublishedVersions: TypeAlias = dict[
    "capo_wafv2.types.version_key_string.VersionKeyString",
    "capo_wafv2.types.managed_rule_set_version.ManagedRuleSetVersion",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PublishedVersions:
    out: PublishedVersions = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_wafv2.types.managed_rule_set_version

        out[key] = capo_wafv2.types.managed_rule_set_version._deserialize_aws_json_1_1(
            value
        )
    return out
