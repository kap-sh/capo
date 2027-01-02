"""Generated from Smithy shape ``com.amazonaws.opensearch#GetDataSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.data_source_name
    import capo_opensearch.types.domain_name


class GetDataSourceRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>The name of the domain.</p>"""
    name: "capo_opensearch.types.data_source_name.DataSourceName"
    """<p>The name of the data source to get information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataSourceRequest) -> dict:
    out: dict = {}
    return out
