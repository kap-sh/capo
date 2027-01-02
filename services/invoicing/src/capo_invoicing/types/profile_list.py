"""Generated from Smithy shape ``com.amazonaws.invoicing#ProfileList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_invoicing.types.invoice_profile

ProfileList: TypeAlias = list["capo_invoicing.types.invoice_profile.InvoiceProfile"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ProfileList:
    import capo_invoicing.types.invoice_profile

    out: ProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_invoicing.types.invoice_profile._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: ProfileList) -> list[Any]:
    import capo_invoicing.types.invoice_profile

    return [
        capo_invoicing.types.invoice_profile._redact_sensitive(item) for item in value
    ]
