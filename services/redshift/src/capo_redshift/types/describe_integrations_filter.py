"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeIntegrationsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.describe_integrations_filter_name
    import capo_redshift.types.describe_integrations_filter_value_list


class DescribeIntegrationsFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_redshift.types.describe_integrations_filter_name.DescribeIntegrationsFilterName"
    ]
    """<p>Specifies the type of integration filter.</p>"""
    values: NotRequired[
        "capo_redshift.types.describe_integrations_filter_value_list.DescribeIntegrationsFilterValueList"
    ]
    """<p>Specifies the values to filter on.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeIntegrationsFilter, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "name" in value:
        import capo_redshift.types.describe_integrations_filter_name

        capo_redshift.types.describe_integrations_filter_name._serialize_query(
            value["name"], pairs, f"{key_prefix}Name"
        )
    if "values" in value:
        import capo_redshift.types.describe_integrations_filter_value_list

        capo_redshift.types.describe_integrations_filter_value_list._serialize_query(
            value["values"], pairs, f"{key_prefix}Values"
        )
