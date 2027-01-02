"""Generated from Smithy shape ``com.amazonaws.iot#BillingGroupMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.creation_date


class BillingGroupMetadata(TypedDict, closed=True):
    creation_date: NotRequired["capo_iot.types.creation_date.CreationDate"]
    """<p>The date the billing group was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BillingGroupMetadata:
    out: BillingGroupMetadata = {}  # type: ignore[typeddict-item]
    if data.get("creationDate") is not None:
        import capo_iot.types.creation_date

        out["creation_date"] = capo_iot.types.creation_date._deserialize_json(
            data["creationDate"]
        )
    return out
