"""Generated from Smithy shape ``com.amazonaws.s3#PutObjectLockConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.request_charged


class PutObjectLockConfigurationOutput(TypedDict, closed=True):
    request_charged: NotRequired["capo_s3.types.request_charged.RequestCharged"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PutObjectLockConfigurationOutput:
    out: PutObjectLockConfigurationOutput = {}  # type: ignore[typeddict-item]
    return out
