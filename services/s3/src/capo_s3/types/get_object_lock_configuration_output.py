"""Generated from Smithy shape ``com.amazonaws.s3#GetObjectLockConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.object_lock_configuration


class GetObjectLockConfigurationOutput(TypedDict, closed=True):
    object_lock_configuration: NotRequired[
        "capo_s3.types.object_lock_configuration.ObjectLockConfiguration"
    ]
    """<p>The specified bucket's Object Lock configuration.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetObjectLockConfigurationOutput:
    out: GetObjectLockConfigurationOutput = {}  # type: ignore[typeddict-item]
    child_object_lock_configuration = el.find("ObjectLockConfiguration")
    if child_object_lock_configuration is not None:
        import capo_s3.types.object_lock_configuration

        out["object_lock_configuration"] = (
            capo_s3.types.object_lock_configuration._deserialize_xml(
                child_object_lock_configuration
            )
        )
    return out
