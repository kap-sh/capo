"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketAnalyticsConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.analytics_configuration


class GetBucketAnalyticsConfigurationOutput(TypedDict, closed=True):
    analytics_configuration: NotRequired[
        "capo_s3.types.analytics_configuration.AnalyticsConfiguration"
    ]
    """<p>The configuration and any analyses for the analytics filter.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketAnalyticsConfigurationOutput:
    out: GetBucketAnalyticsConfigurationOutput = {}  # type: ignore[typeddict-item]
    child_analytics_configuration = el.find("AnalyticsConfiguration")
    if child_analytics_configuration is not None:
        import capo_s3.types.analytics_configuration

        out["analytics_configuration"] = (
            capo_s3.types.analytics_configuration._deserialize_xml(
                child_analytics_configuration
            )
        )
    return out
