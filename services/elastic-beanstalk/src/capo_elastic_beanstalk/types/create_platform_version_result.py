"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#CreatePlatformVersionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.builder
    import capo_elastic_beanstalk.types.platform_summary


class CreatePlatformVersionResult(TypedDict, closed=True):
    platform_summary: NotRequired[
        "capo_elastic_beanstalk.types.platform_summary.PlatformSummary"
    ]
    """<p>Detailed information about the new version of the custom platform.</p>"""
    builder: NotRequired["capo_elastic_beanstalk.types.builder.Builder"]
    """<p>The builder used to create the custom platform.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreatePlatformVersionResult:
    out: CreatePlatformVersionResult = {}  # type: ignore[typeddict-item]
    child_platform_summary = el.find("PlatformSummary")
    if child_platform_summary is not None:
        import capo_elastic_beanstalk.types.platform_summary

        out["platform_summary"] = (
            capo_elastic_beanstalk.types.platform_summary._deserialize_query(
                child_platform_summary
            )
        )
    child_builder = el.find("Builder")
    if child_builder is not None:
        import capo_elastic_beanstalk.types.builder

        out["builder"] = capo_elastic_beanstalk.types.builder._deserialize_query(
            child_builder
        )
    return out
