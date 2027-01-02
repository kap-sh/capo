"""Generated from Smithy shape ``com.amazonaws.assurance#AssessmentReportControlIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.control_id

AssessmentReportControlIdList: TypeAlias = list[
    "capo_assurance.types.control_id.ControlID"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssessmentReportControlIdList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> AssessmentReportControlIdList:
    return [item for item in data if item is not None]
