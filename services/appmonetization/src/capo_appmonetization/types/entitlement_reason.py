"""Generated from Smithy shape ``com.amazonaws.appmonetization#EntitlementReason``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.entitlement_reason_category
    import capo_appmonetization.types.entitlement_reason_code


class EntitlementReason(TypedDict, closed=True):
    category: "capo_appmonetization.types.entitlement_reason_category.EntitlementReasonCategory"
    """The category of the reason for the decision."""
    code: "capo_appmonetization.types.entitlement_reason_code.EntitlementReasonCode"
    """The specific reason code for the decision."""


# --- restJson1 ser/de ---
def serialize_json(value: EntitlementReason) -> dict:
    out: dict = {}
    import capo_appmonetization.types.entitlement_reason_category

    out["category"] = (
        capo_appmonetization.types.entitlement_reason_category.serialize_json(
            value["category"]
        )
    )
    import capo_appmonetization.types.entitlement_reason_code

    out["code"] = capo_appmonetization.types.entitlement_reason_code.serialize_json(
        value["code"]
    )
    return out


def deserialize_json(data: dict) -> EntitlementReason:
    out: EntitlementReason = {}  # type: ignore[typeddict-item]
    if data.get("category") is not None:
        import capo_appmonetization.types.entitlement_reason_category

        out["category"] = (
            capo_appmonetization.types.entitlement_reason_category.deserialize_json(
                data["category"]
            )
        )
    else:
        import typing

        out["category"] = typing.cast(
            "capo_appmonetization.types.entitlement_reason_category.EntitlementReasonCategory",
            "",
        )
    if data.get("code") is not None:
        import capo_appmonetization.types.entitlement_reason_code

        out["code"] = (
            capo_appmonetization.types.entitlement_reason_code.deserialize_json(
                data["code"]
            )
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_appmonetization.types.entitlement_reason_code.EntitlementReasonCode",
            "",
        )
    return out
