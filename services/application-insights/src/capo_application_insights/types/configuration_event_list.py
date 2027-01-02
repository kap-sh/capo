"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ConfigurationEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_insights.types.configuration_event

ConfigurationEventList: TypeAlias = list[
    "capo_application_insights.types.configuration_event.ConfigurationEvent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationEventList:
    import capo_application_insights.types.configuration_event

    out: ConfigurationEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.configuration_event._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConfigurationEventList:
    import capo_application_insights.types.configuration_event

    out: ConfigurationEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.configuration_event._deserialize_cbor(item)
        )
    return out
