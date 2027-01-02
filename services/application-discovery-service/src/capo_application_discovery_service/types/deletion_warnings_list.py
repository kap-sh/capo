"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DeletionWarningsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.deletion_warning

DeletionWarningsList: TypeAlias = list[
    "capo_application_discovery_service.types.deletion_warning.DeletionWarning"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeletionWarningsList:
    import capo_application_discovery_service.types.deletion_warning

    out: DeletionWarningsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.deletion_warning._deserialize_aws_json_1_1(
                item
            )
        )
    return out
