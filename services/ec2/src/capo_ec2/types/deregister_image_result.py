"""Generated from Smithy shape ``com.amazonaws.ec2#DeregisterImageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.delete_snapshot_result_set

DeregisterImageResult = TypedDict(
    "DeregisterImageResult",
    {
        "return": NotRequired["capo_ec2.types.boolean.Boolean"],
        "delete_snapshot_results": NotRequired[
            "capo_ec2.types.delete_snapshot_result_set.DeleteSnapshotResultSet"
        ],
    },
    closed=True,
)


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeregisterImageResult:
    out: DeregisterImageResult = {}  # type: ignore[typeddict-item]
    child_return = el.find("return")
    if child_return is not None:
        out["return"] = (child_return.text or "").lower() == "true"
    child_delete_snapshot_results = el.find("deleteSnapshotResultSet")
    if child_delete_snapshot_results is not None:
        import capo_ec2.types.delete_snapshot_result_set

        out["delete_snapshot_results"] = (
            capo_ec2.types.delete_snapshot_result_set._deserialize_ec2_query(
                child_delete_snapshot_results
            )
        )
    return out
