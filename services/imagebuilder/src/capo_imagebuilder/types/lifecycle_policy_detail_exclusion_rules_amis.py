"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LifecyclePolicyDetailExclusionRulesAmis``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.account_list
    import capo_imagebuilder.types.boolean
    import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis_last_launched
    import capo_imagebuilder.types.string_list
    import capo_imagebuilder.types.tag_map


class LifecyclePolicyDetailExclusionRulesAmis(TypedDict, closed=True):
    is_public: "capo_imagebuilder.types.boolean.Boolean"
    """<p>Configures whether public AMIs are excluded from the lifecycle action.</p>"""
    regions: NotRequired["capo_imagebuilder.types.string_list.StringList"]
    """<p>Configures Amazon Web Services Regions that are excluded from the lifecycle action.</p>"""
    shared_accounts: NotRequired["capo_imagebuilder.types.account_list.AccountList"]
    """<p>The lifecycle action doesn't apply to AMIs that are shared with any of the specified Amazon Web Services accounts.</p>"""
    last_launched: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis_last_launched.LifecyclePolicyDetailExclusionRulesAmisLastLaunched"
    ]
    """<p>Configures Image Builder to exclude AMIs that were launched within the specified time period from lifecycle actions. AMIs with no recorded last-launched time aren't excluded by this rule.</p>"""
    tag_map: NotRequired["capo_imagebuilder.types.tag_map.TagMap"]
    """<p>Lifecycle actions don't apply to AMIs that have any of these tags. Both the key and the value must match.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LifecyclePolicyDetailExclusionRulesAmis) -> dict:
    out: dict = {}
    out["isPublic"] = value.get("is_public", False)
    if "regions" in value:
        import capo_imagebuilder.types.string_list

        out["regions"] = capo_imagebuilder.types.string_list._serialize_json(
            value["regions"]
        )
    if "shared_accounts" in value:
        import capo_imagebuilder.types.account_list

        out["sharedAccounts"] = capo_imagebuilder.types.account_list._serialize_json(
            value["shared_accounts"]
        )
    if "last_launched" in value:
        import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis_last_launched

        out["lastLaunched"] = (
            capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis_last_launched._serialize_json(
                value["last_launched"]
            )
        )
    if "tag_map" in value:
        import capo_imagebuilder.types.tag_map

        out["tagMap"] = capo_imagebuilder.types.tag_map._serialize_json(
            value["tag_map"]
        )
    return out


def _deserialize_json(data: dict) -> LifecyclePolicyDetailExclusionRulesAmis:
    out: LifecyclePolicyDetailExclusionRulesAmis = {}  # type: ignore[typeddict-item]
    if data.get("isPublic") is not None:
        out["is_public"] = data["isPublic"]
    else:
        out["is_public"] = False
    if data.get("regions") is not None:
        import capo_imagebuilder.types.string_list

        out["regions"] = capo_imagebuilder.types.string_list._deserialize_json(
            data["regions"]
        )
    if data.get("sharedAccounts") is not None:
        import capo_imagebuilder.types.account_list

        out["shared_accounts"] = capo_imagebuilder.types.account_list._deserialize_json(
            data["sharedAccounts"]
        )
    if data.get("lastLaunched") is not None:
        import capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis_last_launched

        out["last_launched"] = (
            capo_imagebuilder.types.lifecycle_policy_detail_exclusion_rules_amis_last_launched._deserialize_json(
                data["lastLaunched"]
            )
        )
    if data.get("tagMap") is not None:
        import capo_imagebuilder.types.tag_map

        out["tag_map"] = capo_imagebuilder.types.tag_map._deserialize_json(
            data["tagMap"]
        )
    return out
