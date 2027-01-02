"""Generated from Smithy shape ``com.amazonaws.configservice#AggregatorFilterServicePrincipal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregator_filter_type
    import capo_config_service.types.service_principal_value_list


class AggregatorFilterServicePrincipal(TypedDict, closed=True):
    type: NotRequired[
        "capo_config_service.types.aggregator_filter_type.AggregatorFilterType"
    ]
    """<p>The type of service principal filter to apply. <code>INCLUDE</code> specifies that the list of service principals in the <code>Value</code> field will be aggregated and no other service principals will be filtered.</p>"""
    value: NotRequired[
        "capo_config_service.types.service_principal_value_list.ServicePrincipalValueList"
    ]
    """<p>Comma-separated list of service principals for the linked Amazon Web Services services to filter your aggregated service-linked configuration recorders.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AggregatorFilterServicePrincipal) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_config_service.types.aggregator_filter_type

        out["Type"] = (
            capo_config_service.types.aggregator_filter_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "value" in value:
        import capo_config_service.types.service_principal_value_list

        out["Value"] = (
            capo_config_service.types.service_principal_value_list._serialize_aws_json_1_1(
                value["value"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AggregatorFilterServicePrincipal:
    out: AggregatorFilterServicePrincipal = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_config_service.types.aggregator_filter_type

        out["type"] = (
            capo_config_service.types.aggregator_filter_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Value") is not None:
        import capo_config_service.types.service_principal_value_list

        out["value"] = (
            capo_config_service.types.service_principal_value_list._deserialize_aws_json_1_1(
                data["Value"]
            )
        )
    return out
