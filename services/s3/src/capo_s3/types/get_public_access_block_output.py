"""Generated from Smithy shape ``com.amazonaws.s3#GetPublicAccessBlockOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.public_access_block_configuration


class GetPublicAccessBlockOutput(TypedDict, closed=True):
    public_access_block_configuration: NotRequired[
        "capo_s3.types.public_access_block_configuration.PublicAccessBlockConfiguration"
    ]
    """<p>The <code>PublicAccessBlock</code> configuration currently in effect for this Amazon S3 bucket.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetPublicAccessBlockOutput:
    out: GetPublicAccessBlockOutput = {}  # type: ignore[typeddict-item]
    child_public_access_block_configuration = el.find("PublicAccessBlockConfiguration")
    if child_public_access_block_configuration is not None:
        import capo_s3.types.public_access_block_configuration

        out["public_access_block_configuration"] = (
            capo_s3.types.public_access_block_configuration._deserialize_xml(
                child_public_access_block_configuration
            )
        )
    return out
