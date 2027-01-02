"""Generated from Smithy shape ``com.amazonaws.mediatailor#DescribeVodSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.__timestamp_unix
    import capo_mediatailor.types.ad_break_opportunities
    import capo_mediatailor.types.http_package_configurations


class DescribeVodSourceResponse(TypedDict, closed=True):
    ad_break_opportunities: NotRequired[
        "capo_mediatailor.types.ad_break_opportunities.AdBreakOpportunities"
    ]
    """<p>The ad break opportunities within the VOD source.</p>"""
    arn: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The ARN of the VOD source.</p>"""
    creation_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The timestamp that indicates when the VOD source was created.</p>"""
    http_package_configurations: NotRequired[
        "capo_mediatailor.types.http_package_configurations.HttpPackageConfigurations"
    ]
    """<p>The HTTP package configurations.</p>"""
    last_modified_time: NotRequired[
        "capo_mediatailor.types.__timestamp_unix.__timestampUnix"
    ]
    """<p>The last modified time of the VOD source.</p>"""
    source_location_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the source location associated with the VOD source.</p>"""
    tags: NotRequired["capo_mediatailor.types.__map_of__string.__mapOf__string"]
    """<p>The tags assigned to the VOD source. Tags are key-value pairs that you can associate with Amazon resources to help with organization, access control, and cost tracking. For more information, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/tagging.html">Tagging AWS Elemental MediaTailor Resources</a>.</p>"""
    vod_source_name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The name of the VOD source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeVodSourceResponse:
    out: DescribeVodSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("AdBreakOpportunities") is not None:
        import capo_mediatailor.types.ad_break_opportunities

        out["ad_break_opportunities"] = (
            capo_mediatailor.types.ad_break_opportunities._deserialize_json(
                data["AdBreakOpportunities"]
            )
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("CreationTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["creation_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["CreationTime"]
            )
        )
    if data.get("HttpPackageConfigurations") is not None:
        import capo_mediatailor.types.http_package_configurations

        out["http_package_configurations"] = (
            capo_mediatailor.types.http_package_configurations._deserialize_json(
                data["HttpPackageConfigurations"]
            )
        )
    if data.get("LastModifiedTime") is not None:
        import capo_mediatailor.types.__timestamp_unix

        out["last_modified_time"] = (
            capo_mediatailor.types.__timestamp_unix._deserialize_json(
                data["LastModifiedTime"]
            )
        )
    if data.get("SourceLocationName") is not None:
        out["source_location_name"] = data["SourceLocationName"]
    if data.get("tags") is not None:
        import capo_mediatailor.types.__map_of__string

        out["tags"] = capo_mediatailor.types.__map_of__string._deserialize_json(
            data["tags"]
        )
    if data.get("VodSourceName") is not None:
        out["vod_source_name"] = data["VodSourceName"]
    return out
