"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#UpdateDependencyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.arn
    import capo_resiliencehubv2.types.dependency_criticality
    import capo_resiliencehubv2.types.uuid


class UpdateDependencyRequest(TypedDict, closed=True):
    service_arn: "capo_resiliencehubv2.types.arn.Arn"
    dependency_id: "capo_resiliencehubv2.types.uuid.Uuid"
    """<p>The identifier of the dependency to update.</p>"""
    criticality: NotRequired[
        "capo_resiliencehubv2.types.dependency_criticality.DependencyCriticality"
    ]
    """<p>The updated criticality level of the dependency.</p>"""
    comment: NotRequired["str"]
    """<p>A comment about the dependency.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateDependencyRequest) -> dict:
    out: dict = {}
    out["serviceArn"] = value["service_arn"]
    out["dependencyId"] = value["dependency_id"]
    if "criticality" in value:
        import capo_resiliencehubv2.types.dependency_criticality

        out["criticality"] = (
            capo_resiliencehubv2.types.dependency_criticality._serialize_json(
                value["criticality"]
            )
        )
    if "comment" in value:
        out["comment"] = value["comment"]
    return out
