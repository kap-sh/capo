"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribeDomainConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name


class DescribeDomainConfigRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>Name of the OpenSearch Service domain configuration that you want to describe.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeDomainConfigRequest) -> dict:
    out: dict = {}
    return out
