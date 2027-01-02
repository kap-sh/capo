"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketIntelligentTieringConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.intelligent_tiering_configuration


class GetBucketIntelligentTieringConfigurationOutput(TypedDict, closed=True):
    intelligent_tiering_configuration: NotRequired[
        "capo_s3.types.intelligent_tiering_configuration.IntelligentTieringConfiguration"
    ]
    """<p>Container for S3 Intelligent-Tiering configuration.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketIntelligentTieringConfigurationOutput:
    out: GetBucketIntelligentTieringConfigurationOutput = {}  # type: ignore[typeddict-item]
    child_intelligent_tiering_configuration = el.find("IntelligentTieringConfiguration")
    if child_intelligent_tiering_configuration is not None:
        import capo_s3.types.intelligent_tiering_configuration

        out["intelligent_tiering_configuration"] = (
            capo_s3.types.intelligent_tiering_configuration._deserialize_xml(
                child_intelligent_tiering_configuration
            )
        )
    return out
