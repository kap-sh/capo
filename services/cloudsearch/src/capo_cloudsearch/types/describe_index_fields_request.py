"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DescribeIndexFieldsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.boolean
    import capo_cloudsearch.types.domain_name
    import capo_cloudsearch.types.dynamic_field_name_list


class DescribeIndexFieldsRequest(TypedDict, closed=True):
    domain_name: "capo_cloudsearch.types.domain_name.DomainName"
    """<p>The name of the domain you want to describe.</p>"""
    field_names: NotRequired[
        "capo_cloudsearch.types.dynamic_field_name_list.DynamicFieldNameList"
    ]
    """<p>A list of the index fields you want to describe. If not specified, information is returned for all configured index fields.</p>"""
    deployed: NotRequired["capo_cloudsearch.types.boolean.Boolean"]
    """<p>Whether to display the deployed configuration (<code>true</code>) or include any pending changes (<code>false</code>). Defaults to <code>false</code>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeIndexFieldsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DomainName", str(value["domain_name"])))
    if "field_names" in value:
        import capo_cloudsearch.types.dynamic_field_name_list

        capo_cloudsearch.types.dynamic_field_name_list._serialize_query(
            value["field_names"], pairs, f"{key_prefix}FieldNames"
        )
    if "deployed" in value:
        pairs.append(
            (f"{key_prefix}Deployed", "true" if value["deployed"] else "false")
        )
