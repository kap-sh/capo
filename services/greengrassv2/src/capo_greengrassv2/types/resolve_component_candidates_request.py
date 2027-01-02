"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ResolveComponentCandidatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.component_candidate_list
    import capo_greengrassv2.types.component_platform


class ResolveComponentCandidatesRequest(TypedDict, closed=True):
    platform: NotRequired[
        "capo_greengrassv2.types.component_platform.ComponentPlatform"
    ]
    """<p>The platform to use to resolve compatible components.</p>"""
    component_candidates: NotRequired[
        "capo_greengrassv2.types.component_candidate_list.ComponentCandidateList"
    ]
    """<p>The list of components to resolve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResolveComponentCandidatesRequest) -> dict:
    out: dict = {}
    if "platform" in value:
        import capo_greengrassv2.types.component_platform

        out["platform"] = capo_greengrassv2.types.component_platform._serialize_json(
            value["platform"]
        )
    if "component_candidates" in value:
        import capo_greengrassv2.types.component_candidate_list

        out["componentCandidates"] = (
            capo_greengrassv2.types.component_candidate_list._serialize_json(
                value["component_candidates"]
            )
        )
    return out
