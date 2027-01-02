"""Generated from Smithy shape ``com.amazonaws.s3control#GetPublicAccessBlockOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.public_access_block_configuration


class GetPublicAccessBlockOutput(TypedDict, closed=True):
    public_access_block_configuration: NotRequired[
        "capo_s3_control.types.public_access_block_configuration.PublicAccessBlockConfiguration"
    ]
    """<p>The <code>PublicAccessBlock</code> configuration currently in effect for this Amazon Web Services account.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetPublicAccessBlockOutput:
    out: GetPublicAccessBlockOutput = {}  # type: ignore[typeddict-item]
    child_public_access_block_configuration = el.find("PublicAccessBlockConfiguration")
    if child_public_access_block_configuration is not None:
        import capo_s3_control.types.public_access_block_configuration

        out["public_access_block_configuration"] = (
            capo_s3_control.types.public_access_block_configuration._deserialize_xml(
                child_public_access_block_configuration
            )
        )
    return out
