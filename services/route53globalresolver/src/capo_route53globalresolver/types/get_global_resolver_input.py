"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#GetGlobalResolverInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53globalresolver.types.resource_id


class GetGlobalResolverInput(TypedDict, closed=True):
    global_resolver_id: "capo_route53globalresolver.types.resource_id.ResourceId"
    """<p>The ID of the Route 53 Global Resolver to retrieve information about.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetGlobalResolverInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetGlobalResolverInput:
    out: GetGlobalResolverInput = {}  # type: ignore[typeddict-item]
    if data.get("globalResolverId") is not None:
        out["global_resolver_id"] = data["globalResolverId"]
    else:
        out["global_resolver_id"] = ""
    return out
