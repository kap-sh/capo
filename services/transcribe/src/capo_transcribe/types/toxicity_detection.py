"""Generated from Smithy shape ``com.amazonaws.transcribe#ToxicityDetection``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.toxicity_detection_settings

ToxicityDetection: TypeAlias = list[
    "capo_transcribe.types.toxicity_detection_settings.ToxicityDetectionSettings"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ToxicityDetection) -> list:
    import capo_transcribe.types.toxicity_detection_settings

    out: list = []
    for item in value:
        out.append(
            capo_transcribe.types.toxicity_detection_settings._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ToxicityDetection:
    import capo_transcribe.types.toxicity_detection_settings

    out: ToxicityDetection = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.toxicity_detection_settings._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ToxicityDetection) -> list:
    import capo_transcribe.types.toxicity_detection_settings

    out: list = []
    for item in value:
        out.append(
            capo_transcribe.types.toxicity_detection_settings._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> ToxicityDetection:
    import capo_transcribe.types.toxicity_detection_settings

    out: ToxicityDetection = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transcribe.types.toxicity_detection_settings._deserialize_cbor(item)
        )
    return out
