"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DescribeDomainsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name_list


class DescribeDomainsRequest(TypedDict, closed=True):
    domain_names: NotRequired["capo_cloudsearch.types.domain_name_list.DomainNameList"]
    """<p>The names of the domains you want to include in the response.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeDomainsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "domain_names" in value:
        import capo_cloudsearch.types.domain_name_list

        capo_cloudsearch.types.domain_name_list._serialize_query(
            value["domain_names"], pairs, f"{key_prefix}DomainNames"
        )
