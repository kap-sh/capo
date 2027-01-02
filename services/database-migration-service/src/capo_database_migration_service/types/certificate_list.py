"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#CertificateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_database_migration_service.types.certificate

CertificateList: TypeAlias = list[
    "capo_database_migration_service.types.certificate.Certificate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CertificateList:
    import capo_database_migration_service.types.certificate

    out: CertificateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_database_migration_service.types.certificate._deserialize_aws_json_1_1(
                item
            )
        )
    return out
