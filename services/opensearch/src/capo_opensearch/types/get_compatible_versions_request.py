"""Generated from Smithy shape ``com.amazonaws.opensearch#GetCompatibleVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name


class GetCompatibleVersionsRequest(TypedDict, closed=True):
    domain_name: NotRequired["capo_opensearch.types.domain_name.DomainName"]
    """<p>The name of an existing domain. Provide this parameter to limit the results to a single domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCompatibleVersionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCompatibleVersionsRequest:
    out: GetCompatibleVersionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    return out
