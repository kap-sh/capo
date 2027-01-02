"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#MicrovmImageVersionSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_lambda_microvms.types.microvm_image_version_summary

MicrovmImageVersionSummaryList: TypeAlias = list[
    "capo_lambda_microvms.types.microvm_image_version_summary.MicrovmImageVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MicrovmImageVersionSummaryList:
    import capo_lambda_microvms.types.microvm_image_version_summary

    out: MicrovmImageVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lambda_microvms.types.microvm_image_version_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: MicrovmImageVersionSummaryList) -> list[Any]:
    import capo_lambda_microvms.types.microvm_image_version_summary

    return [
        capo_lambda_microvms.types.microvm_image_version_summary._redact_sensitive(item)
        for item in value
    ]
