"""Generated from Smithy shape ``com.amazonaws.continuum#CreateTargetDomainInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.domain_verification_method
    import capo_continuum.types.tag_map


class CreateTargetDomainInput(TypedDict, closed=True):
    target_domain_name: "str"
    """<p>Domain name of the target domain.</p>"""
    verification_method: (
        "capo_continuum.types.domain_verification_method.DomainVerificationMethod"
    )
    """<p>Verification method for the target domain.</p>"""
    tags: NotRequired["capo_continuum.types.tag_map.TagMap"]
    """<p>Tags to add to the target domain when it's created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateTargetDomainInput) -> dict:
    out: dict = {}
    out["targetDomainName"] = value["target_domain_name"]
    import capo_continuum.types.domain_verification_method

    out["verificationMethod"] = (
        capo_continuum.types.domain_verification_method._serialize_json(
            value["verification_method"]
        )
    )
    if "tags" in value:
        import capo_continuum.types.tag_map

        out["tags"] = capo_continuum.types.tag_map._serialize_json(value["tags"])
    return out
