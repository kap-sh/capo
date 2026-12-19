"""Generated from Smithy shape ``com.amazonaws.continuum#IssuePatchDelivery``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.issue_patch_delivery_count
    import capo_continuum.types.issue_patch_delivery_failure_reasons
    import capo_continuum.types.issue_patch_delivery_skipped_reasons
    import capo_continuum.types.issue_patch_delivery_status


class IssuePatchDelivery(TypedDict, closed=True):
    status: "capo_continuum.types.issue_patch_delivery_status.IssuePatchDeliveryStatus"
    """<p>The current status of the resource.</p>"""
    patch_count: (
        "capo_continuum.types.issue_patch_delivery_count.IssuePatchDeliveryCount"
    )
    """<p>The patch Count.</p>"""
    succeeded_count: (
        "capo_continuum.types.issue_patch_delivery_count.IssuePatchDeliveryCount"
    )
    """<p>The succeeded Count.</p>"""
    failed_count: (
        "capo_continuum.types.issue_patch_delivery_count.IssuePatchDeliveryCount"
    )
    """<p>The failed Count.</p>"""
    failure_reasons: NotRequired[
        "capo_continuum.types.issue_patch_delivery_failure_reasons.IssuePatchDeliveryFailureReasons"
    ]
    """<p>The failure Reasons.</p>"""
    skipped_reasons: NotRequired[
        "capo_continuum.types.issue_patch_delivery_skipped_reasons.IssuePatchDeliverySkippedReasons"
    ]
    """<p>Distinct modeled reasons of the skipped deliveries, in ascending order. Absent when no skipped delivery has a reason.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: IssuePatchDelivery) -> dict:
    out: dict = {}
    import capo_continuum.types.issue_patch_delivery_status

    out["status"] = capo_continuum.types.issue_patch_delivery_status.serialize_json(
        value["status"]
    )
    out["patchCount"] = value["patch_count"]
    out["succeededCount"] = value["succeeded_count"]
    out["failedCount"] = value["failed_count"]
    if "failure_reasons" in value:
        import capo_continuum.types.issue_patch_delivery_failure_reasons

        out["failureReasons"] = (
            capo_continuum.types.issue_patch_delivery_failure_reasons.serialize_json(
                value["failure_reasons"]
            )
        )
    if "skipped_reasons" in value:
        import capo_continuum.types.issue_patch_delivery_skipped_reasons

        out["skippedReasons"] = (
            capo_continuum.types.issue_patch_delivery_skipped_reasons.serialize_json(
                value["skipped_reasons"]
            )
        )
    return out


def deserialize_json(data: dict) -> IssuePatchDelivery:
    out: IssuePatchDelivery = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_continuum.types.issue_patch_delivery_status

        out["status"] = (
            capo_continuum.types.issue_patch_delivery_status.deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.issue_patch_delivery_status.IssuePatchDeliveryStatus",
            "",
        )
    if data.get("patchCount") is not None:
        out["patch_count"] = data["patchCount"]
    else:
        out["patch_count"] = 0
    if data.get("succeededCount") is not None:
        out["succeeded_count"] = data["succeededCount"]
    else:
        out["succeeded_count"] = 0
    if data.get("failedCount") is not None:
        out["failed_count"] = data["failedCount"]
    else:
        out["failed_count"] = 0
    if data.get("failureReasons") is not None:
        import capo_continuum.types.issue_patch_delivery_failure_reasons

        out["failure_reasons"] = (
            capo_continuum.types.issue_patch_delivery_failure_reasons.deserialize_json(
                data["failureReasons"]
            )
        )
    if data.get("skippedReasons") is not None:
        import capo_continuum.types.issue_patch_delivery_skipped_reasons

        out["skipped_reasons"] = (
            capo_continuum.types.issue_patch_delivery_skipped_reasons.deserialize_json(
                data["skippedReasons"]
            )
        )
    return out
