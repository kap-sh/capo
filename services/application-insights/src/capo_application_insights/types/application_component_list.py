"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ApplicationComponentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_insights.types.application_component

ApplicationComponentList: TypeAlias = list[
    "capo_application_insights.types.application_component.ApplicationComponent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ApplicationComponentList:
    import capo_application_insights.types.application_component

    out: ApplicationComponentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.application_component._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ApplicationComponentList:
    import capo_application_insights.types.application_component

    out: ApplicationComponentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.application_component._deserialize_cbor(
                item
            )
        )
    return out
