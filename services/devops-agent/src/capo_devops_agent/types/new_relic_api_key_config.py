"""Generated from Smithy shape ``com.amazonaws.devopsagent#NewRelicApiKeyConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.new_relic_alert_policy_ids
    import capo_devops_agent.types.new_relic_api_key
    import capo_devops_agent.types.new_relic_application_ids
    import capo_devops_agent.types.new_relic_entity_guids
    import capo_devops_agent.types.new_relic_region


class NewRelicApiKeyConfig(TypedDict, closed=True):
    api_key: "capo_devops_agent.types.new_relic_api_key.NewRelicApiKey"
    """<p>New Relic User API Key</p>"""
    account_id: "str"
    """<p>New Relic Account ID</p>"""
    region: "capo_devops_agent.types.new_relic_region.NewRelicRegion"
    """<p>New Relic region (US or EU)</p>"""
    application_ids: NotRequired[
        "capo_devops_agent.types.new_relic_application_ids.NewRelicApplicationIds"
    ]
    """<p>List of monitored APM application IDs in New Relic</p>"""
    entity_guids: NotRequired[
        "capo_devops_agent.types.new_relic_entity_guids.NewRelicEntityGuids"
    ]
    """<p>List of globally unique IDs for New Relic resources (apps, hosts, services)</p>"""
    alert_policy_ids: NotRequired[
        "capo_devops_agent.types.new_relic_alert_policy_ids.NewRelicAlertPolicyIds"
    ]
    """<p>List of alert policy IDs grouping related conditions</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NewRelicApiKeyConfig) -> dict:
    out: dict = {}
    out["apiKey"] = value["api_key"]
    out["accountId"] = value["account_id"]
    import capo_devops_agent.types.new_relic_region

    out["region"] = capo_devops_agent.types.new_relic_region._serialize_json(
        value["region"]
    )
    if "application_ids" in value:
        import capo_devops_agent.types.new_relic_application_ids

        out["applicationIds"] = (
            capo_devops_agent.types.new_relic_application_ids._serialize_json(
                value["application_ids"]
            )
        )
    if "entity_guids" in value:
        import capo_devops_agent.types.new_relic_entity_guids

        out["entityGuids"] = (
            capo_devops_agent.types.new_relic_entity_guids._serialize_json(
                value["entity_guids"]
            )
        )
    if "alert_policy_ids" in value:
        import capo_devops_agent.types.new_relic_alert_policy_ids

        out["alertPolicyIds"] = (
            capo_devops_agent.types.new_relic_alert_policy_ids._serialize_json(
                value["alert_policy_ids"]
            )
        )
    return out


def _redact_sensitive(value: NewRelicApiKeyConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "api_key" in value:
        out["api_key"] = "*** Sensitive Data Redacted ***"
    return out
