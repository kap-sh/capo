"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#GetGlobalResolverInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.resource_id


class GetGlobalResolverInput(TypedDict, closed=True):
    global_resolver_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>The ID of the Route 53 Global Resolver to retrieve information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetGlobalResolverInput) -> dict:
    out: dict = {}
    return out
