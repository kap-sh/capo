"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribeElasticsearchInstanceTypeLimitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.domain_name
    import capo_elasticsearch_service.types.elasticsearch_version_string
    import capo_elasticsearch_service.types.es_partition_instance_type


class DescribeElasticsearchInstanceTypeLimitsRequest(TypedDict, closed=True):
    domain_name: NotRequired["capo_elasticsearch_service.types.domain_name.DomainName"]
    """<p> DomainName represents the name of the Domain that we are trying to modify. This should be present only if we are querying for Elasticsearch <code> <a>Limits</a> </code> for existing domain. </p>"""
    instance_type: "capo_elasticsearch_service.types.es_partition_instance_type.ESPartitionInstanceType"
    """<p> The instance type for an Elasticsearch cluster for which Elasticsearch <code> <a>Limits</a> </code> are needed. </p>"""
    elasticsearch_version: "capo_elasticsearch_service.types.elasticsearch_version_string.ElasticsearchVersionString"
    """<p> Version of Elasticsearch for which <code> <a>Limits</a> </code> are needed. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeElasticsearchInstanceTypeLimitsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeElasticsearchInstanceTypeLimitsRequest:
    out: DescribeElasticsearchInstanceTypeLimitsRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("InstanceType") is not None:
        import capo_elasticsearch_service.types.es_partition_instance_type

        out["instance_type"] = (
            capo_elasticsearch_service.types.es_partition_instance_type.deserialize_json(
                data["InstanceType"]
            )
        )
    else:
        import typing

        out["instance_type"] = typing.cast(
            "capo_elasticsearch_service.types.es_partition_instance_type.ESPartitionInstanceType",
            "",
        )
    if data.get("ElasticsearchVersion") is not None:
        out["elasticsearch_version"] = data["ElasticsearchVersion"]
    else:
        out["elasticsearch_version"] = ""
    return out
