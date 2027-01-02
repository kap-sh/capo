"""Generated from Smithy shape ``com.amazonaws.applicationinsights#ObservationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_insights.types.observation

ObservationList: TypeAlias = list[
    "capo_application_insights.types.observation.Observation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ObservationList:
    import capo_application_insights.types.observation

    out: ObservationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.observation._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ObservationList:
    import capo_application_insights.types.observation

    out: ObservationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_insights.types.observation._deserialize_cbor(item))
    return out
