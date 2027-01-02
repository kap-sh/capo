"""Generated from Smithy shape ``com.amazonaws.billing#ContractDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_billing.errors import DeserializationError
from capo_billing.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_billing.types.private_pricing_addendum


class ContractDetailsPrivatePricingAddendumMember(TypedDict, closed=True):
    privatePricingAddendum: (
        "capo_billing.types.private_pricing_addendum.PrivatePricingAddendum"
    )


ContractDetails: TypeAlias = (
    ContractDetailsPrivatePricingAddendumMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ContractDetails:
    if data.get("privatePricingAddendum") is not None:
        import capo_billing.types.private_pricing_addendum

        return {
            "privatePricingAddendum": capo_billing.types.private_pricing_addendum._deserialize_aws_json_1_0(
                data["privatePricingAddendum"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ContractDetails: no recognized variant key")


def _redact_sensitive(value: ContractDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "privatePricingAddendum" in value:
        import capo_billing.types.private_pricing_addendum

        out["privatePricingAddendum"] = (
            capo_billing.types.private_pricing_addendum._redact_sensitive(
                value["privatePricingAddendum"]
            )
        )
    return out
