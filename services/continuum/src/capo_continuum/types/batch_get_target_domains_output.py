"""Generated from Smithy shape ``com.amazonaws.continuum#BatchGetTargetDomainsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.target_domain_id_list
    import capo_continuum.types.target_domain_list


class BatchGetTargetDomainsOutput(TypedDict, closed=True):
    target_domains: NotRequired[
        "capo_continuum.types.target_domain_list.TargetDomainList"
    ]
    """<p>List of retrieved target domains.</p>"""
    not_found: NotRequired[
        "capo_continuum.types.target_domain_id_list.TargetDomainIdList"
    ]
    """<p>List of target domain IDs that could not be found.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetTargetDomainsOutput:
    out: BatchGetTargetDomainsOutput = {}  # type: ignore[typeddict-item]
    if data.get("targetDomains") is not None:
        import capo_continuum.types.target_domain_list

        out["target_domains"] = (
            capo_continuum.types.target_domain_list._deserialize_json(
                data["targetDomains"]
            )
        )
    if data.get("notFound") is not None:
        import capo_continuum.types.target_domain_id_list

        out["not_found"] = capo_continuum.types.target_domain_id_list._deserialize_json(
            data["notFound"]
        )
    return out
