"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IntentConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_customer_profiles.errors import DeserializationError, SerializationError
from capo_customer_profiles.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_customer_profiles.types.last_search_intent_config
    import capo_customer_profiles.types.price_sensitivity_config
    import capo_customer_profiles.types.upgrade_upsell_propensity_config
    import capo_customer_profiles.types.web_session_summary_config


class IntentConfigPriceSensitivityConfigMember(TypedDict, closed=True):
    PriceSensitivityConfig: (
        "capo_customer_profiles.types.price_sensitivity_config.PriceSensitivityConfig"
    )


class IntentConfigWebSessionSummaryConfigMember(TypedDict, closed=True):
    WebSessionSummaryConfig: "capo_customer_profiles.types.web_session_summary_config.WebSessionSummaryConfig"


class IntentConfigUpgradeUpsellPropensityConfigMember(TypedDict, closed=True):
    UpgradeUpsellPropensityConfig: "capo_customer_profiles.types.upgrade_upsell_propensity_config.UpgradeUpsellPropensityConfig"


class IntentConfigLastSearchIntentConfigMember(TypedDict, closed=True):
    LastSearchIntentConfig: (
        "capo_customer_profiles.types.last_search_intent_config.LastSearchIntentConfig"
    )


IntentConfig: TypeAlias = (
    IntentConfigPriceSensitivityConfigMember
    | IntentConfigWebSessionSummaryConfigMember
    | IntentConfigUpgradeUpsellPropensityConfigMember
    | IntentConfigLastSearchIntentConfigMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: IntentConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IntentConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "PriceSensitivityConfig" in value:
        import capo_customer_profiles.types.price_sensitivity_config

        return {
            "PriceSensitivityConfig": capo_customer_profiles.types.price_sensitivity_config._serialize_json(
                value["PriceSensitivityConfig"]
            )
        }
    elif "WebSessionSummaryConfig" in value:
        import capo_customer_profiles.types.web_session_summary_config

        return {
            "WebSessionSummaryConfig": capo_customer_profiles.types.web_session_summary_config._serialize_json(
                value["WebSessionSummaryConfig"]
            )
        }
    elif "UpgradeUpsellPropensityConfig" in value:
        import capo_customer_profiles.types.upgrade_upsell_propensity_config

        return {
            "UpgradeUpsellPropensityConfig": capo_customer_profiles.types.upgrade_upsell_propensity_config._serialize_json(
                value["UpgradeUpsellPropensityConfig"]
            )
        }
    elif "LastSearchIntentConfig" in value:
        import capo_customer_profiles.types.last_search_intent_config

        return {
            "LastSearchIntentConfig": capo_customer_profiles.types.last_search_intent_config._serialize_json(
                value["LastSearchIntentConfig"]
            )
        }
    else:
        raise SerializationError("IntentConfig: no variant present")


def _deserialize_json(data: dict) -> IntentConfig:
    if data.get("PriceSensitivityConfig") is not None:
        import capo_customer_profiles.types.price_sensitivity_config

        return {
            "PriceSensitivityConfig": capo_customer_profiles.types.price_sensitivity_config._deserialize_json(
                data["PriceSensitivityConfig"]
            )
        }
    elif data.get("WebSessionSummaryConfig") is not None:
        import capo_customer_profiles.types.web_session_summary_config

        return {
            "WebSessionSummaryConfig": capo_customer_profiles.types.web_session_summary_config._deserialize_json(
                data["WebSessionSummaryConfig"]
            )
        }
    elif data.get("UpgradeUpsellPropensityConfig") is not None:
        import capo_customer_profiles.types.upgrade_upsell_propensity_config

        return {
            "UpgradeUpsellPropensityConfig": capo_customer_profiles.types.upgrade_upsell_propensity_config._deserialize_json(
                data["UpgradeUpsellPropensityConfig"]
            )
        }
    elif data.get("LastSearchIntentConfig") is not None:
        import capo_customer_profiles.types.last_search_intent_config

        return {
            "LastSearchIntentConfig": capo_customer_profiles.types.last_search_intent_config._deserialize_json(
                data["LastSearchIntentConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("IntentConfig: no recognized variant key")
