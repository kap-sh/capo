"""Generated from Smithy shape ``com.amazonaws.guardduty#UnprocessedDataSourcesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.malware_protection_configuration_result


class UnprocessedDataSourcesResult(TypedDict, closed=True):
    malware_protection: NotRequired[
        "capo_guardduty.types.malware_protection_configuration_result.MalwareProtectionConfigurationResult"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedDataSourcesResult:
    out: UnprocessedDataSourcesResult = {}  # type: ignore[typeddict-item]
    if data.get("malwareProtection") is not None:
        import capo_guardduty.types.malware_protection_configuration_result

        out["malware_protection"] = (
            capo_guardduty.types.malware_protection_configuration_result._deserialize_json(
                data["malwareProtection"]
            )
        )
    return out
