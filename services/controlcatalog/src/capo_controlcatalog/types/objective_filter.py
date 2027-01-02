"""Generated from Smithy shape ``com.amazonaws.controlcatalog#ObjectiveFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controlcatalog.types.domain_resource_filter_list


class ObjectiveFilter(TypedDict, closed=True):
    domains: NotRequired[
        "capo_controlcatalog.types.domain_resource_filter_list.DomainResourceFilterList"
    ]
    """<p>The domain that's used as filter criteria.</p> <p>You can use this parameter to specify one domain ARN at a time. Passing multiple ARNs in the <code>ObjectiveFilter</code> isn’t supported.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ObjectiveFilter) -> dict:
    out: dict = {}
    if "domains" in value:
        import capo_controlcatalog.types.domain_resource_filter_list

        out["Domains"] = (
            capo_controlcatalog.types.domain_resource_filter_list._serialize_json(
                value["domains"]
            )
        )
    return out
