"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#decoderManifestSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.decoder_manifest_summary

decoderManifestSummaries: TypeAlias = list[
    "capo_iotfleetwise.types.decoder_manifest_summary.DecoderManifestSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> decoderManifestSummaries:
    import capo_iotfleetwise.types.decoder_manifest_summary

    out: decoderManifestSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.decoder_manifest_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
