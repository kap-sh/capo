"""Generated from Smithy shape ``com.amazonaws.endusermessaging#BrandProfileAttributeSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.brand_profile_attribute_summary

BrandProfileAttributeSummaryList: TypeAlias = list[
    "capo_endusermessaging.types.brand_profile_attribute_summary.BrandProfileAttributeSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BrandProfileAttributeSummaryList:
    import capo_endusermessaging.types.brand_profile_attribute_summary

    out: BrandProfileAttributeSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_endusermessaging.types.brand_profile_attribute_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: BrandProfileAttributeSummaryList) -> list[Any]:
    import capo_endusermessaging.types.brand_profile_attribute_summary

    return [
        capo_endusermessaging.types.brand_profile_attribute_summary._redact_sensitive(
            item
        )
        for item in value
    ]
