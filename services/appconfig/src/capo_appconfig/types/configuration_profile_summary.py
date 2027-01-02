"""Generated from Smithy shape ``com.amazonaws.appconfig#ConfigurationProfileSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.configuration_profile_type
    import capo_appconfig.types.id
    import capo_appconfig.types.long_name
    import capo_appconfig.types.uri
    import capo_appconfig.types.validator_type_list


class ConfigurationProfileSummary(TypedDict, closed=True):
    application_id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The application ID.</p>"""
    id: NotRequired["capo_appconfig.types.id.Id"]
    """<p>The ID of the configuration profile.</p>"""
    name: NotRequired["capo_appconfig.types.long_name.LongName"]
    """<p>The name of the configuration profile.</p>"""
    location_uri: NotRequired["capo_appconfig.types.uri.Uri"]
    """<p>The URI location of the configuration.</p>"""
    validator_types: NotRequired[
        "capo_appconfig.types.validator_type_list.ValidatorTypeList"
    ]
    """<p>The types of validators in the configuration profile.</p>"""
    type: NotRequired[
        "capo_appconfig.types.configuration_profile_type.ConfigurationProfileType"
    ]
    """<p>The type of configurations contained in the profile. AppConfig supports <code>feature flags</code> and <code>freeform</code> configurations. We recommend you create feature flag configurations to enable or disable new features and freeform configurations to distribute configurations to an application. When calling this API, enter one of the following values for <code>Type</code>:</p> <p> <code>AWS.AppConfig.FeatureFlags</code> </p> <p> <code>AWS.Freeform</code> </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationProfileSummary:
    out: ConfigurationProfileSummary = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("LocationUri") is not None:
        out["location_uri"] = data["LocationUri"]
    if data.get("ValidatorTypes") is not None:
        import capo_appconfig.types.validator_type_list

        out["validator_types"] = (
            capo_appconfig.types.validator_type_list._deserialize_json(
                data["ValidatorTypes"]
            )
        )
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
