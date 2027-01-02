"""Generated from Smithy shape ``com.amazonaws.xray#SamplingTargetDocumentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.sampling_target_document

SamplingTargetDocumentList: TypeAlias = list[
    "capo_xray.types.sampling_target_document.SamplingTargetDocument"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SamplingTargetDocumentList:
    import capo_xray.types.sampling_target_document

    out: SamplingTargetDocumentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.sampling_target_document._deserialize_json(item))
    return out
